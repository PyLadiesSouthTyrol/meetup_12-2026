# PyLadies South Tyrol — Code & Cake 🍰🐍

A small Python project for practicing **test-driven development** [(TDD)](https://martinfowler.com/bliki/TestDrivenDevelopment.html) at our PyLadies South Tyrol meetup, before tackling [Advent of Code](https://adventofcode.com/2026) puzzles together.

## Project files

```text
code-and-cakes/
├── code_add.py         # Example implementation
├── test_add.py         # Tests written with pytest
├── input_numbers.txt   # Sample input data
├── requirements.txt    # Python dependencies (pytest)
└── README.md
```

## Setup

This project requires Python 3.
Don't forget to setup your project environment:
```bash
python -m venv .venv
```

Activate the virtual environment:

- **macOS / Linux:** `source .venv/bin/activate`
- **Windows PowerShell:** `.\.venv\Scripts\Activate.ps1`
- **Windows CMD:** `.venv\Scripts\activate.bat`

We will use the [pytest](https://docs.pytest.org/en/stable/) Python package.
Install it as dependency:

```bash
echo "pytest" > requirements.txt
python -m pip install -r requirements.txt
```

## Run the tests and example

```bash
python -m pytest -v
python code_add.py
```

## Our TDD workflow

1. **Red:** Write a test for a small development task. Run it and see it fail.
2. **Green:** Write the simplest code that makes the test pass.
3. **Refactor:** Improve the code while keeping the tests green.

Then try the same approach on an **Advent of Code** puzzle: start with its example input, write a test for the expected output, and build your solution step by step. Try to team up, solve a puzzle together and learn from each other. We will save some time at the end of this session to share our learnings.

Also take breaks and have some cake or Christmas cookies! 💜

## Feedback 
Connect to us if you have feedback, question or ideas for other workshops.
[Linkedin](https://www.linkedin.com/in/pyladies-south-tyrol-37b611449/)
[Github](https://github.com/PyLadiesSouthTyrol)