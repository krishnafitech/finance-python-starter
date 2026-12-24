# finance-python-starter

Five short Python lessons for beginners, using small money and budget examples.

Standard library only. No setup beyond Python.

## Lessons

1. Variables and arithmetic with money
2. Lists and totals
3. Dictionaries for budget lines
4. Functions for variance percent
5. Reading a small CSV file with the csv module

Files: `lessons/en/`. `lessons/manifest.json` lists the lessons and their titles. Lesson 5 reads `lessons/data/expenses.csv`.

## Install

```
pip install -e .
```

## Use

Run from the repo root (or pass `--lessons-dir path/to/lessons`):

```
fpstart list
fpstart run 1
```

You can also run a lesson file directly:

```
python lessons/en/03_dictionaries.py
```

The best way to learn is to open a lesson, change a number, and run it again.

## Tests

```
pip install pytest
pytest -q
```

The tests run every lesson, check known values in lessons 1 and 5, and check the command line.

## Limits

- These are first steps only. There are no exercises with answers yet.
- Amounts and the CSV file are invented sample data.

## License

MIT. Copyright (c) 2026 Krishna Singh. You may use, change and share this code if you keep the copyright notice. See [LICENSE](LICENSE).
