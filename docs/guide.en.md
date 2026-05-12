# Guide (English)

## 1. Clone and setup

1. Clone repository
2. Create virtual environment
3. Install dependencies

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If activation is blocked in PowerShell:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 2. Learning path

1. Start from `exercises/cw1/01_tax_income`
2. Move to `exercises/cw2/*`
3. Then `exercises/cw3/*`

For each exercise:

1. Read `prompt.md`
2. Complete `starter.py` or `starter.html`
3. Compare with `solution.py` or `solution.html`

## 3. Run tests

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_*.py"
```

## 4. Use migrated originals

This repository keeps open-source-safe exercises and modules only.

For migration details, see:

- `docs/migration_map.md`
- `docs/migration_notes.md`

## 5. License

MIT License. See `LICENSE`.
