import ast
import re
from pathlib import Path

from fpstart.cli import main
from fpstart.lessons import find_lessons_dir, lesson_path, load_manifest, run_lesson

ROOT = Path(__file__).resolve().parents[1] / "lessons"
LESSONS = load_manifest(ROOT)
NUM = re.compile(r"-?\d+(?:\.\d+)?")
DEVANAGARI = re.compile(r"[\u0900-\u097F]")


class _BlankStrings(ast.NodeTransformer):
    def visit_Constant(self, node):
        if isinstance(node.value, str):
            return ast.copy_location(ast.Constant(""), node)
        return node


def shape(path: Path) -> str:
    return ast.dump(_BlankStrings().visit(ast.parse(path.read_text(encoding="utf-8"))))


def test_manifest_lists_five_lessons_with_both_languages():
    assert [x["number"] for x in LESSONS] == [1, 2, 3, 4, 5]
    for item in LESSONS:
        assert set(item["title"]) == {"en", "hi"}
        for lang in ("en", "hi"):
            assert lesson_path(ROOT, item, lang).is_file()


def test_every_lesson_runs_in_both_languages():
    for item in LESSONS:
        for lang in ("en", "hi"):
            res = run_lesson(lesson_path(ROOT, item, lang), capture=True)
            assert res.returncode == 0, (item["file"], lang, res.stderr)
            assert res.stdout.strip()


def test_english_and_hindi_print_the_same_numbers():
    for item in LESSONS:
        en = run_lesson(lesson_path(ROOT, item, "en"), capture=True).stdout
        hi = run_lesson(lesson_path(ROOT, item, "hi"), capture=True).stdout
        assert NUM.findall(en) == NUM.findall(hi), item["file"]
        assert len(en.splitlines()) == len(hi.splitlines())


def test_code_is_identical_apart_from_text_and_comments():
    for item in LESSONS:
        assert shape(lesson_path(ROOT, item, "en")) == shape(lesson_path(ROOT, item, "hi")), item["file"]


def test_hindi_lessons_use_devanagari():
    for item in LESSONS:
        src = lesson_path(ROOT, item, "hi").read_text(encoding="utf-8")
        comments = [ln for ln in src.splitlines() if ln.strip().startswith("#")]
        assert comments and all(DEVANAGARI.search(c) for c in comments)
        out = run_lesson(lesson_path(ROOT, item, "hi"), capture=True).stdout
        assert DEVANAGARI.search(out)


def test_known_values():
    out = run_lesson(lesson_path(ROOT, LESSONS[0], "en"), capture=True).stdout
    assert "Savings: 24000" in out and "Price with tax: 1416.0" in out
    out = run_lesson(lesson_path(ROOT, LESSONS[4], "en"), capture=True).stdout
    assert "Total budget: 81000.0" in out


def test_cli_list_and_run(capsys):
    assert main(["--lessons-dir", str(ROOT), "list", "--lang", "hi"]) == 0
    assert "पैसों" in capsys.readouterr().out
    assert main(["--lessons-dir", str(ROOT), "run", "4", "--lang", "en"]) == 0
    assert "Food over the limit: True" in capsys.readouterr().out
    assert main(["--lessons-dir", str(ROOT), "run", "9"]) == 1


def test_finds_lessons_from_repo_root(monkeypatch):
    monkeypatch.chdir(ROOT.parent)
    assert find_lessons_dir() == ROOT
