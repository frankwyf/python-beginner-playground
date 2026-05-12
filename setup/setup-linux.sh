#!/usr/bin/env bash
set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
cd "$PROJECT_ROOT" || exit 1

print_header() {
  echo "=========================================="
  echo "Python Beginner Playground Setup (Linux)"
  echo "=========================================="
  echo
}

pause_if_interactive() {
  if [ -t 1 ]; then
    echo
    read -r -p "Press Enter to exit..." _
  fi
}

fail() {
  echo
  echo "[ERROR] Setup failed."
  echo "Please copy the messages above and ask for help."
  pause_if_interactive
  exit 1
}

find_python() {
  if command -v python3 >/dev/null 2>&1; then
    echo "python3"
    return 0
  fi

  if command -v python >/dev/null 2>&1; then
    echo "python"
    return 0
  fi

  return 1
}

print_header

PYTHON_CMD="$(find_python)" || {
  echo "[ERROR] Python 3 was not found."
  echo "Install Python 3 using your package manager, then run again."
  fail
}

echo "[INFO] Using Python command: ${PYTHON_CMD}"
"${PYTHON_CMD}" --version || fail

if [ ! -d ".venv" ]; then
  echo "[INFO] Creating virtual environment in .venv ..."
  "${PYTHON_CMD}" -m venv .venv || fail
else
  echo "[INFO] Found existing .venv folder. Reusing it."
fi

echo "[INFO] Activating .venv ..."
# shellcheck disable=SC1091
source .venv/bin/activate || fail

echo "[INFO] Upgrading pip ..."
python -m pip install --upgrade pip || fail

if [ -f requirements.txt ]; then
  echo "[INFO] Installing dependencies from requirements.txt ..."
  pip install -r requirements.txt || fail
else
  echo "[WARN] requirements.txt not found. Skipping dependency install."
fi

echo
echo "[SUCCESS] Environment is ready."
echo "Next step:"
echo "  python exercises/cw1/01_tax_income/starter.py"

pause_if_interactive
exit 0
