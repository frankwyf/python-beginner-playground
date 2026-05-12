# Contributing

Thanks for contributing.

## Practice-first contribution style

- Add or improve exercise folders under `exercises/`
- Keep one clear `prompt.md` + `starter` + `solution`
- Prefer beginner-friendly variable names and comments

## Code contributions

1. Keep code in `src/beginner_playground/` small and readable
2. Add or update tests under `tests/`
3. Run:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_*.py"
```

## Migration contributions

If you migrate additional coursework files:

- add corresponding exercise units under `exercises/`
- add or update reusable modules under `src/beginner_playground/` when needed
- add matching tests under `tests/`
- update `docs/migration_map.md` and `docs/migration_notes.md`

## Licensing

- By contributing, you agree your contribution is released under the MIT License in this repository.
- Do not include third-party files unless their license allows redistribution.
