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

- copy originals into `legacy/`
- add corresponding exercise units under `exercises/`
- update `docs/migration_map.md`
