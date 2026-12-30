#!/usr/bin/env python3
"""Refresh tracked docs/manuscript/hydrated/ copies from output/manuscript/.

The tokenized numbered sections remain canonical for the rendering pipeline.
This script copies the rendered sections listed in docs/manuscript/config.yaml
and copies referenced images so the source and snapshot use the same figures.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "docs" / "manuscript" / "config.yaml"
RENDERED = ROOT / "output" / "manuscript"
PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")


def main() -> int:
    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    files = config.get("files") or []
    hydrated = [f for f in files if isinstance(f, str) and f.startswith("hydrated/")]
    if not hydrated:
        print("config.yaml has no hydrated/ entries", file=sys.stderr)
        return 2
    missing = []
    figures = CONFIG.parent / "figures"
    images: set[Path] = set()
    sections: dict[str, str] = {}
    for rel in hydrated:
        name = rel.removeprefix("hydrated/")
        source = RENDERED / name
        if not source.is_file():
            missing.append(str(source))
            continue
        text = source.read_text(encoding="utf-8")
        # Both rendered link styles refer to the generator's PNGs.
        text = text.replace("](figures/", "](../figures/")
        for image in re.findall(r"\]\(\.\./figures/([A-Za-z0-9_-]+\.png)\)", text):
            generated = ROOT / "output" / "figures" / image
            if not generated.is_file():
                missing.append(str(generated))
                continue
            images.add(generated)
        if PLACEHOLDER.search(text):
            print(f"unresolved placeholder in {source}", file=sys.stderr)
            return 1
        sections[rel] = text
    if missing:
        print("render the manuscript first; missing: " + ", ".join(missing), file=sys.stderr)
        return 1
    figures.mkdir(exist_ok=True)
    for image_path in sorted(images):
        shutil.copyfile(image_path, figures / image_path.name)
    for rel, content in sections.items():
        target = CONFIG.parent / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        print(f"refreshed {rel}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
