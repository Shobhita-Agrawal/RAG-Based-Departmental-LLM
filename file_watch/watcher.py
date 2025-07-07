import time
import logging
from watchdog.observers import Observer # type: ignore
from watchdog.events import LoggingEventHandler # type: ignore
import getpass
from pathlib import Path

from dotenv import load_dotenv
import os



for handler in logging.root.handlers[:]:
    logging.root.removeHandler(handler)

user = getpass.getuser()

log_format = f"%(asctime)s,{user},%(message)s"
log_datefmt = "%Y-%m-%d %H:%M:%S"

logging.basicConfig(
    level=logging.INFO,
    format=log_format,
    datefmt=log_datefmt,
    handlers=[
        logging.FileHandler("dblog.log", mode="a"),
        logging.StreamHandler()
    ]
)




MAIN_PATH = os.getenv("MAIN_PATH")

raw_path = MAIN_PATH / "db raw"
md_path = MAIN_PATH / "db md"

print("🔍 Checking file correspondence between db raw and db md...\n")
logging.info("Checking file correspondence between db raw and db md...")

raw_files = {f.stem for f in raw_path.glob("*") if f.suffix.lower() in {".pdf", ".xlsx"}}
md_files = {f.stem for f in md_path.glob("*.md")}

# Check which raw files are cached
for stem in raw_files:
    md_file = md_path / (stem + ".md")
    if md_file.exists():
        msg = f"{stem} has cached markdown"
    else:
        msg = f"{stem} missing cached markdown"
    logging.info(msg)

# Check which .md files are orphaned
orphans = md_files - raw_files
if orphans:
    print("\n Orphaned .md files with no corresponding raw file:")
    for orphan in orphans:
        msg = f"{orphan}.md is orphaned"
        logging.info(msg)
else:
    logging.info("No orphaned markdown files found.")

event_handler = LoggingEventHandler()
observer = Observer()
observer.schedule(event_handler, path=MAIN_PATH, recursive=True)
observer.start()

print(f"📁 Watching folder: {MAIN_PATH}")
print("🔁 Press Ctrl+C to stop.\n")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop() 
observer.join()