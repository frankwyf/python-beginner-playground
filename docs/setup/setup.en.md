# Quick Setup (Beginner Friendly)

This guide is the fastest way to start the playground.

## 1) One-click setup

- Windows: double-click [setup/setup-windows.bat](../../setup/setup-windows.bat)
- macOS: double-click [setup/setup-macos.command](../../setup/setup-macos.command)
- Linux: run [setup/setup-linux.sh](../../setup/setup-linux.sh)

## 2) If macOS/Linux says permission denied

Run once from terminal in the project root:

```bash
chmod +x setup/setup-macos.command setup/setup-linux.sh
```

Then run:

```bash
./setup/setup-macos.command
# or
./setup/setup-linux.sh
```

## 3) Start your first exercise

```bash
python exercises/cw1/01_tax_income/starter.py
```

## 4) Optional: run tests

### Windows (cmd)

```bat
set PYTHONPATH=src
python -m unittest discover -s tests -p "test_*.py"
```

### PowerShell

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_*.py"
```

### macOS/Linux

```bash
PYTHONPATH=src python -m unittest discover -s tests -p "test_*.py"
```

## 5) Common issues

- Python not found:
  Install Python 3 first, then re-run the setup script.
- pip install failed:
  Check network connection and run setup again.
- Activation blocked on Windows PowerShell:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then run setup again.
