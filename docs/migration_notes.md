# Migration Notes

Original practice files were reviewed from:

- `cw 1`
- `cw 2`
- `cw3`

## What was kept

- Core algorithm ideas and beginner exercises.
- Data processing and plotting concepts.
- Reusable modules under `src/beginner_playground/` with unit tests.

## What was excluded

- Course material mirrors (`learning material` HTML/CSS/JS bundles).
- Assignment PDFs/docx and temporary Office lock files.
- ZIP archives with personal identifiers.
- Large media folders.
- Directly copied raw student-related datasets.

## Technical cleanup

- Unified module names to snake_case.
- Added tests and package layout under `src/`.
- Replaced hardcoded script entry behavior with importable functions.
- Added synthetic datasets in `data/`.

## Current repository policy

- This repository does not include private coursework archives.
- It keeps only open-source-safe exercises, sample data, and refactored code.
- License metadata is MIT in both `pyproject.toml` and `LICENSE`.
