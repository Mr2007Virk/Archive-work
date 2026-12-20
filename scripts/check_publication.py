#!/usr/bin/env python3
from pathlib import Path
import hashlib, json, sys
ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "data" / "integrity-manifest.json").read_text(encoding="utf-8"))
data_path = ROOT / "data" / "demo-archive.json"
if hashlib.sha256(data_path.read_bytes()).hexdigest() != manifest.get("sha256"): print("FAIL: hash"); sys.exit(1)
data = json.loads(data_path.read_text(encoding="utf-8"))
if data.get("dataset_type") != "fictional_demo_only": print("FAIL: marker"); sys.exit(1)
for rec in data.get("records", []):
    if not str(rec.get("id","")).startswith("DEMO-") or not str(rec.get("source_id","")).startswith("DEMO-"): print("FAIL: id"); sys.exit(1)
BAD_NAMES = ["philosophy_archive.sqlite3", "owner_pin.txt", "philosophy_books_verbatim_v3.json", "structured archive and handoff"]
BAD_TEXT = ["japneet9038ai25-cell", "chitkara", ".edu.in", "philosophy-0r-so-related", "anthropic_api_key", "ghp_", "github_pat_"]
TEXT_EXTS = {".md", ".txt", ".json", ".html", ".js", ".css", ".py", ".yml", ".yaml", ".bat", ".sh"}
for p in ROOT.rglob("*"):
    if "/.git/" in p.as_posix() or p.name == "check_publication.py": continue
    if any(fn in p.name.lower() for fn in BAD_NAMES): print("FAIL: filename", p.name); sys.exit(1)
    if p.is_file() and p.suffix.lower() in TEXT_EXTS:
        txt = p.read_text(encoding="utf-8", errors="replace").lower()
        for m in BAD_TEXT:
            if m in txt: print("FAIL: marker", m, "in", p.relative_to(ROOT)); sys.exit(1)
print("PASS: public dataset hash, fictional markers, filename and full-content privacy checks verified.")
