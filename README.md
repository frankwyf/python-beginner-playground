# Python Beginner Playground

A beginner-first Python practice repo. Clone it, open it, and start coding with minimal setup.

## Language Guides

- English: [docs/guide.en.md](docs/guide.en.md)
- 中文: [docs/guide.zh.md](docs/guide.zh.md)
- 日本語: [docs/guide.ja.md](docs/guide.ja.md)

## What Is Inside

- `exercises/`: practice tasks (`prompt.md`, `starter.py`/`starter.html`, `solution.py`/`solution.html`)
- `src/beginner_playground/`: reusable Python modules used in tests
- `tests/`: unit tests
- `data/`: sample data files for file and visualization exercises
- `docs/`: multilingual guides and migration notes

## One-Click Setup (Recommended)

For a shorter beginner checklist, see [SETUP.md](SETUP.md).

If you are new to programming, use these scripts first:

- Windows: double-click [setup/setup-windows.bat](setup/setup-windows.bat)
- macOS: double-click [setup/setup-macos.command](setup/setup-macos.command)
- Linux: right-click and run in terminal, or run `./setup/setup-linux.sh`

After setup finishes, run your first exercise:

```powershell
python exercises/cw1/01_tax_income/starter.py
```

### First-time note for macOS/Linux

If the script is not executable yet, run once:

```bash
chmod +x setup/setup-macos.command setup/setup-linux.sh
```

Then run:

```bash
./setup/setup-macos.command
./setup/setup-linux.sh
```

## Manual Setup (Fallback)

### 1) Open folder in VS Code

Open this repository folder in VS Code.

### 2) Open Terminal in VS Code

Menu: **Terminal -> New Terminal**

### 3) Copy and run these commands (one block)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once and retry:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 4) Start your first exercise

1. Open [exercises/README.md](exercises/README.md)
2. Start with [exercises/cw1/01_tax_income](exercises/cw1/01_tax_income)
3. Read `prompt.md`
4. Edit `starter.py`
5. Run from terminal:

```powershell
python exercises/cw1/01_tax_income/starter.py
```

### 5) Optional: run all tests

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_*.py"
```

## Learning Path

1. CW1 basics: `exercises/cw1/*`
2. CW2 strings/files/csv: `exercises/cw2/*`
3. CW3 data/report/web: `exercises/cw3/*`

For each exercise:

1. Read `prompt.md`
2. Finish `starter.*`
3. Compare with `solution.*`

## License

This project is licensed under the MIT License.

- Full text: [LICENSE](LICENSE)
- SPDX identifier: `MIT`

## Notes About Source Migration

See [docs/migration_map.md](docs/migration_map.md) and [docs/migration_notes.md](docs/migration_notes.md) for what was kept, transformed, or excluded when building this open-source-safe playground.
