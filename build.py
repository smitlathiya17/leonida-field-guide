"""Build the self-contained desktop/mobile atlas with Python 3."""
import base64
import json
from pathlib import Path

root = Path(__file__).resolve().parent
template = (root / "atlas.template.html").read_text(encoding="utf-8")
data = json.loads((root / "locations.json").read_text(encoding="utf-8"))
assert len({row[0] for row in data["rows"]}) == len(data["rows"])
assert all(template.count(token) == 1 for token in (
    "__LEONIDA_DATA__", "__LEONIDA_BASEMAP__"
))
embedded = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
basemap = base64.b64encode((root / "leonida-basemap.png").read_bytes()).decode("ascii")
output = template.replace("__LEONIDA_BASEMAP__", "data:image/png;base64," + basemap)
output = output.replace("__LEONIDA_DATA__", embedded)
(root / "index.html").write_text(output, encoding="utf-8")
