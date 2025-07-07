"""
Thin wrapper around the local Qdrant instance (SQLite/rocksdb backend)

• Single collection 'master' (simpler ops)
• Payload carries {dept, roles:[…], …}
• Retrieval enforces BOTH dept and role-tier ACL
"""

import hashlib, uuid
from typing import List, Dict

from qdrant_client import QdrantClient
from qdrant_client.http.models import (
    VectorParams, Distance, PointStruct,
    Filter, FieldCondition, MatchValue,
)
from sentence_transformers import SentenceTransformer


# ---------------------------------------------------------------- helpers
def _stable_id(text: str, filename: str) -> str:
    h = hashlib.sha1((filename + text).encode()).hexdigest()
    return str(uuid.UUID(h[:32]))


# ---------------------------------------------------------------- class
class Qdrant:
    COLLECTION = "master"

    #HIGH TO LOW perms
    ROLE_DICT: Dict[str, List[str]] = {
        "IT":                  ["IT-high", "IT-mid", "IT-low"],
        "PRODUCT_ENGINEERING": ["PRODUCT_ENGINEERING-high", "PRODUCT_ENGINEERING-mid", "PRODUCT_ENGINEERING-low"],
        "SYSTEMS":           ["SYSTEMS-high", "SYSTEMS-mid", "SYSTEMS-low"],
    }

    # ── ctor ─────────────────────────────────────────────────────────────
    def __init__(self, embedding_model: SentenceTransformer, vector_len: int, main_path: str):
        self.embed  = embedding_model
        self.dim    = vector_len
        self.client = QdrantClient(path=f"{main_path}/qdrant_folder")

        if not self.client.collection_exists(self.COLLECTION):
            self.client.create_collection(
                collection_name=self.COLLECTION,
                vectors_config=VectorParams(size=self.dim, distance=Distance.COSINE),
            )

    # ── ACL helper ───────────────────────────────────────────────────────
    def extendedRoles(self, dept: str, user_role: str) -> List[str]:
        """
        SYSTEMS-high    → {SYSTEMS-high, SYSTEMS-mid, SYSTEMS-low}
        SYSTEMS-mid     → {SYSTEMS-mid,  SYSTEMS-low}
        SYSTEMS-low    → {SYSTEMS-low}
        """
        try:
            tiers        = self.ROLE_DICT[dept]
            start_index  = tiers.index(user_role)
            return tiers[start_index:]          # inclusive downward tier
        except (KeyError, ValueError):
            return []

    # ── upload ───────────────────────────────────────────────────────────
    def uploadQdrant(
        self,
        docs: List[str],
        filenames: List[str],
        roles: List[List[str]],
        dept: str,
        payloads: List[dict] = None,
    ):
        if payloads is None:
            payloads = [
                {"filename": f, "roles": r, "dept": dept}
                for f, r in zip(filenames, roles)
            ]

        vectors = self.embed.encode(docs, convert_to_tensor=False)
        points  = [
            PointStruct(
                id=_stable_id(docs[i], filenames[i]),
                vector=vectors[i],
                payload=payloads[i],
            )
            for i in range(len(docs))
        ]

        self.client.upsert(
            collection_name=self.COLLECTION,
            points=points,
            wait=True
        )

    # ── query / retrieval ────────────────────────────────────────────────
    def qdrantRetrive(
        self,
        query: str,
        topk: int,
        dept: str,
        user_role: str,
        extra_filter: FieldCondition = None,
    ):
        q_vec = self.embed.encode(query)

        role_conditions = [
            FieldCondition(key="roles", match=MatchValue(value=r))
            for r in self.extendedRoles(dept, user_role)
        ]

        must_filters = [
            Filter(should=role_conditions),
            FieldCondition(key="dept",  match=MatchValue(value=dept)),
        ]
        if extra_filter:
            must_filters.append(extra_filter)

        return self.client.query_points(
            collection_name=self.COLLECTION,
            query=q_vec,
            query_filter=Filter(must=must_filters),
            limit=topk,
            with_vectors=True,
            with_payload=True,
        )

    # ── convenience – product discovery (unchanged) ─────────────────────
    def all_products(self) -> set:
        res, _ = self.client.scroll(
            collection_name=self.COLLECTION,
            with_payload=["product"],
            limit=20_000
        )
        return {p.payload.get("product") for p in res if p.payload.get("product")}
