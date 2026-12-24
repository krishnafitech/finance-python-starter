import re
from pathlib import Path

from fpstart.cli import main
from fpstart.lessons import find_lessons_dir, lesson_path, load_manifest, run_lesson

ROOT = Path(__file__).resolve().parents[1] / "lessons"
LESSONS = load_manifest(ROOT)
NON_ASCII = re.compile(r"[^\x00-\x7F]")


def test_manifest_lists_five_lessons():
    assert [x["number"] for x in LESSONS] == [1, 2, 3, 4, 5]
    for item in LESSONS:
        assert isinstance(item["title"], str) and item["title"]
        assert lesson_path(ROOT, item).is_file()


def test_every_lesson_runs():
    for item in LESSONS:
        res = run_lesson(lesson_path(ROOT, item), capture=True)
        assert res.returncode == 0, (item["file"], res.stderr)
        assert res.stdout.strip()


def test_lessons_are_plain_english_text():
    for item in LESSONS:
        src = lesson_path(ROOT, item).read_text(encoding="utf-8")
        assert not NON_ASCII.search(src), item["file"]
        assert [ln for ln in src.splitlines() if ln.strip().startswith("#")], item["file"]


def test_only_english_lessons_ship():
    assert sorted(p.name for p in ROOT.iterdir() if p.is_dir()) == ["data", "en"]


def test_known_values():
    out = run_lesson(lesson_path(ROOT, LESSONS[0]), capture=True).stdout
    assert "Savings: 24000" in out and "Price with tax: 1416.0" in out
    out = run_lesson(lesson_path(ROOT, LESSONS[4]), capture=True).stdout
    assert "Total budget: 81000.0" in out


def test_cli_list_and_run(capsys):
    assert main(["--lessons-dir", str(ROOT), "list"]) == 0
    assert "Variables and arithmetic with money" in capsys.readouterr().out
    assert main(["--lessons-dir", str(ROOT), "run", "4"]) == 0
    assert "Food over the limit: True" in capsys.readouterr().out
    assert main(["--lessons-dir", str(ROOT), "run", "9"]) == 1


def test_finds_lessons_from_repo_root(monkeypatch):
    monkeypatch.chdir(ROOT.parent)
    assert find_lessons_dir() == ROOT
