"""Build a static site that uses the same cleaned feed as the JSON API."""

import json
from pathlib import Path
from shutil import copytree

from .feed import load, search

ROOT = Path(__file__).resolve().parents[1]


def main():
    output = ROOT / "dist"
    jobs = search(load(ROOT / "data" / "jobs.json"))
    copytree(ROOT / "web", output, dirs_exist_ok=True)
    (output / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
    print(f"Built {len(jobs)} roles in {output}")


if __name__ == "__main__":
    main()
