"""Five short beginner Python lessons on finance data, in English and Hindi."""
from __future__ import annotations

import argparse
import sys

from .lessons import LANGS, find_lessons_dir, get_lesson, lesson_path, load_manifest, run_lesson


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="fpstart", description=__doc__)
    p.add_argument("--lessons-dir", help="folder that holds manifest.json (default: ./lessons)")
    sub = p.add_subparsers(dest="cmd", required=True)
    ls = sub.add_parser("list", help="list lessons")
    ls.add_argument("--lang", choices=LANGS, default="en")
    rn = sub.add_parser("run", help="run one lesson")
    rn.add_argument("number", type=int)
    rn.add_argument("--lang", choices=LANGS, default="en")
    a = p.parse_args(argv)

    try:
        root = find_lessons_dir(a.lessons_dir)
        lessons = load_manifest(root)
        if a.cmd == "list":
            for item in lessons:
                print(f"{item['number']}  {item['title'][a.lang]}  ({a.lang}/{item['file']})")
            return 0
        lesson = get_lesson(lessons, a.number)
    except (FileNotFoundError, ValueError, KeyError) as e:
        print(f"ERROR {e}", file=sys.stderr)
        return 1
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    res = run_lesson(lesson_path(root, lesson, a.lang), capture=True)
    sys.stdout.write(res.stdout)
    sys.stderr.write(res.stderr)
    return res.returncode


if __name__ == "__main__":
    sys.exit(main())
