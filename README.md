# Python Beginner Playground

An open-source, pull-and-practice repository rebuilt from beginner coursework.

## Language Guides

- English: [docs/guide.en.md](docs/guide.en.md)
- 中文: [docs/guide.zh.md](docs/guide.zh.md)
- 日本語: [docs/guide.ja.md](docs/guide.ja.md)

## What You Can Do Here

- Pull this repo and practice each exercise with starter code.
- Compare your answer with a reference solution.
- Run tests for the cleaned reusable modules in `src/`.
- Keep private reference materials locally in `legacy/` (ignored by git).

## Project Layout

- `exercises/`: hands-on tasks with `prompt.md`, `starter`, and `solution`
- `legacy/`: local-only private reference materials (git ignored)
- `src/beginner_playground/`: refactored reusable modules
- `tests/`: unit tests for core modules
- `docs/`: guides and migration mapping

## Quick Start (Windows PowerShell)

### 1) Create and activate virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies

```powershell
pip install -r requirements.txt
```

### 3) Start practicing

1. Open [exercises/README.md](exercises/README.md)
2. Pick one folder, such as [exercises/cw1/01_tax_income](exercises/cw1/01_tax_income)
3. Read `prompt.md`
4. Complete `starter.py`
5. Compare with `solution.py`

Fast self-test flow:

1. Start with `exercises/cw1/01_tax_income/starter.py`
2. Implement TODOs and run that file directly
3. Compare with `exercises/cw1/01_tax_income/solution.py`
4. Repeat with one CW2 and one CW3 exercise

### 4) Run tests (optional)

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_*.py"
```

## Migration Coverage

Migration details are documented in [docs/migration_map.md](docs/migration_map.md).

This repository includes almost all open-source-safe practice content from:

- `cw 1`
- `cw 2`
- `cw3`

## Excluded Items

To reduce legal/copyright risk, these are excluded:

- assignment PDFs, docx, zip submission packages
- mirrored third-party course asset bundles in `cw3/learning material/`
- large media files

## Privacy Notes For legacy

- `legacy/` is ignored by git via `.gitignore`.
- This means it stays on your local machine and is not pushed by default.
- If a file in `legacy/` was already tracked in a git repo, untrack it once with:

```powershell
git rm -r --cached legacy
git commit -m "Stop tracking private legacy materials"
```
