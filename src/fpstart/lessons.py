"""Find, list and run lessons."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

LANGS = ("en", "hi")


def find_lessons_dir(explicit: str | None = None) -> Path:
    """Use --lessons-dir if given, else lessons/ in the current folder, else the repo copy."""
    candidates = [Path(explicit)] if explicit else [Path.cwd() / "lessons",
                                                     Path(__file__).resolve().parents[2] / "lessons"]
    for c in candidates:
        if (c / "manifest.json").is_file():
            return c
    raise FileNotFoundError("lessons/manifest.json not found; run from the repo root or pass --lessons-dir")


def load_manifest(root: Path) -> list[dict]:
    data = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    return sorted(data["lessons"], key=lambda x: x["number"])


def lesson_path(root: Path, lesson: dict, lang: str) -> Path:
    if lang not in LANGS:
        raise ValueError(f"lang must be one of {', '.join(LANGS)}")
    return root / lang / lesson["file"]


def get_lesson(lessons: list[dict], number: int) -> dict:
    for item in lessons:
        if item["number"] == number:
            return item
    raise ValueError(f"no lesson {number}; lessons are {', '.join(str(x['number']) for x in lessons)}")


def run_lesson(path: Path, capture: bool = False) -> subprocess.CompletedProcess:
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
    return subprocess.run([sys.executable, str(path)], env=env, capture_output=capture,
                          text=True, encoding="utf-8")
