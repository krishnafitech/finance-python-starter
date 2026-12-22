# finance-python-starter

Five short Python lessons for beginners, using small money and budget examples. Every lesson comes in English and in Hindi. The code is the same in both. Only the comments and the printed text change, and the Hindi versions use Devanagari.

Standard library only. No setup beyond Python.

## Lessons

1. Variables and arithmetic with money
2. Lists and totals
3. Dictionaries for budget lines
4. Functions for variance percent
5. Reading a small CSV file with the csv module

Files: `lessons/en/` and `lessons/hi/`. `lessons/manifest.json` lists the lessons and their titles in both languages. Lesson 5 reads `lessons/data/expenses.csv`.

## Install

```
pip install -e .
```

## Use

Run from the repo root (or pass `--lessons-dir path/to/lessons`):

```
fpstart list --lang en
fpstart list --lang hi
fpstart run 1 --lang en
fpstart run 1 --lang hi
```

You can also run a lesson file directly:

```
python lessons/hi/03_dictionaries.py
```

The best way to learn is to open a lesson, change a number, and run it again.

## Tests

```
pip install pytest
pytest -q
```

The tests run every lesson in both languages, check that the English and Hindi versions print the same numbers, and check that the code is the same once text and comments are set aside.

## Limits

- These are first steps only. There are no exercises with answers yet.
- Amounts and the CSV file are invented sample data.
- On some Windows consoles Hindi text may not show correctly. `fpstart run` sets UTF-8 output; a console font with Devanagari support is also needed.

## License

MIT
