#!/Users/yusong/miniforge3/bin/python
"""Pre-render paper equations using Pandoc. Jekyll needs no math plugin."""
import json
import subprocess
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[1]
mathml = {}
for path in (root / "_publications").glob("*.md"):
    paper = yaml.safe_load(path.read_text().split("---", 2)[1])
    if paper.get("published") is False:
        continue
    for section in paper.get("sections", []):
        for equation in section.get("equations", []):
            tex = equation["tex"]
            html = subprocess.run(
                ["pandoc", "-f", "markdown", "-t", "html5", "--mathml", "--wrap=none"],
                input="$$" + tex + "$$", text=True, capture_output=True, check=True,
            ).stdout.strip().removeprefix("<p>").removesuffix("</p>")
            if not html.startswith("<math ") or not html.endswith("</math>"):
                raise ValueError(f"Failed to render {tex}")
            mathml[tex] = html
(root / "_data/mathml.json").write_text(json.dumps(mathml, indent=2, ensure_ascii=False) + "\n")
