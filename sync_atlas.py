"""Update the embedded, offline-capable snapshot from antenna_atlas.json."""
from pathlib import Path
import json

root = Path(__file__).resolve().parent
page = root / "index.html"
html = page.read_text(encoding="utf8")
data = json.loads((root / "antenna_atlas.json").read_text(encoding="utf8"))
if data["version"] != 1:
    raise ValueError("Expected Research Atlas v1")
for collection in ("reviews", "categories", "milestones", "plans"):
    ids = [item["id"] for item in data[collection]]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Duplicate ID in {collection}")
marker = "window.ResearchAtlasDemo="
start = html.index(marker) + len(marker)
_, length = json.JSONDecoder().raw_decode(html[start:])
snapshot = json.dumps(data, indent=2, ensure_ascii=False).replace("<", r"\u003c")
page.write_text(html[:start] + snapshot + html[start+length:], encoding="utf8")

# Keep the shared reading guide separate from user-editable browser records.
notes = (root / "PARETO.md").read_text(encoding="utf8").split("\n## ")[1:]
if len(notes) != 5:
    raise ValueError("Expected research object and four review sections")
marker = "const frontNotes = "
html = page.read_text(encoding="utf8")
start = html.index(marker) + len(marker)
_, length = json.JSONDecoder().raw_decode(html[start:])
snapshot = json.dumps(notes, ensure_ascii=False, indent=2).replace("<", r"\u003c")
page.write_text(html[:start] + snapshot + html[start+length:], encoding="utf8")
