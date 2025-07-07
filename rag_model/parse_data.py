"""
DF-driven ingest:

• `df` must contain at least:  path, dept, roles  (roles is list[str])
• Each file is converted to Markdown via Docling, chunked on “## ” headings,
  and uploaded to the single Qdrant collection with payload:
      {dept, roles, filename, product, heading, heading_chain, …}
"""

import os, re
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv
from docling.document_converter import DocumentConverter


PRODUCT_RE = re.compile(r"[A-Z][A-Z0-9_-]{2,}")


def _product_from_filename(fname: str) -> str:
    stem = Path(fname).stem.upper()
    m = PRODUCT_RE.search(stem)
    return m.group(0) if m else stem


class Conversion:
    def __init__(self, chunk_size: int, qdrant, df):
        load_dotenv()
        self.MAIN_PATH  = Path(os.getenv("MAIN_PATH")).expanduser()
        self.chunk_size = chunk_size
        self.qdrant     = qdrant
        self.df         = df                       # <-- back again
        self.converter  = DocumentConverter()

        self.process_all_files()

    def split_markdown(self, md: str):
        lines           = md.split("\n")
        current_parent  = "<root>"
        current_heading = None
        buf             = []

        def flush_body():
            if current_heading and buf:
                chain = (
                    [current_parent, current_heading]
                    if current_parent != "<root>" else [current_heading]
                )
                txt = "\n".join(buf).strip()
                if txt:
                    yield txt, current_heading, current_parent, chain
                buf.clear()

        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith("## "):
                j = i + 1
                while j < len(lines) and lines[j].strip() == "":
                    j += 1
                next_is_header = j < len(lines) and lines[j].startswith("## ")

                yield from flush_body()

                if next_is_header:
                    current_parent, current_heading = line.strip(), None
                else:
                    current_heading = line.strip()
                i += 1
                continue
            buf.append(line)
            i += 1

        yield from flush_body()

        # ───────────────────────────────────────────────────────────── ingest
    def process_all_files(self):
        """
        Walk through the classification DataFrame produced by FileTag.
        Each non-NaN cell contains {'file': Path, 'roles': [...] }.
        """
        import pandas as pd  # local import to avoid top-level dependency

        if self.df is None or self.df.empty:
            print("[parse_data] DataFrame is empty; nothing to ingest.")
            return

        for dept in self.df.columns:
            for cell in self.df[dept]:
                # skip NaNs / empty cells
                if cell is None or (isinstance(cell, float) and pd.isna(cell)):
                    continue
                try:
                    file_path = Path(cell["file"]).expanduser()
                    if not file_path.exists():
                        print(f"[parse_data] ⚠  Missing: {file_path}")
                        continue

                    # roles → ["IT-high", ...]
                    base_roles = cell["roles"]
                    base_roles = base_roles if isinstance(base_roles, list) else [base_roles]
                    roles = [f"{dept}-{tier}" for tier in base_roles]

                    name    = file_path.name
                    product = _product_from_filename(name)

                    # --- markdown cache ----------------------------------
                    cache = self.MAIN_PATH / "db_md" / f"{file_path.stem}.md"
                    if cache.exists():
                        md = cache.read_text("utf-8")
                    else:
                        md = (
                            self.converter.convert(str(file_path))
                            .document
                            .export_to_markdown()
                        )
                        cache.write_text(md, "utf-8")

                    # --- chunk + payload ---------------------------------
                    docs, payloads = [], []
                    for body, heading, parent, chain in self.split_markdown(md):
                        docs.append(body)
                        payloads.append(
                            {
                                "filename":       name,
                                "product":        product,
                                "dept":           dept,
                                "roles":          roles,
                                "heading":        heading,
                                "parent_heading": parent,
                                "heading_chain":  " > ".join(chain),
                                "content_type":   "prose",
                                "text": body
                            }
                        )

                    if docs:
                        self.qdrant.uploadQdrant(
                            docs,
                            [name] * len(docs),
                            [roles] * len(docs),
                            dept,
                            payloads=payloads,
                        )
                        print(f"[parse_data] {len(docs):>3} chunks → Qdrant ({name})")

                except Exception as e:
                    print(f"[parse_data] {file_path.name}: {e}")

