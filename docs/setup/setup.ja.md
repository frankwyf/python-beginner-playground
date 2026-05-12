# クイックセットアップ（初心者向け）

このガイドは、Playground を最短で始めるための手順です。

## 1) ワンクリックセットアップ

- Windows: [setup/setup-windows.bat](../../setup/setup-windows.bat) をダブルクリック
- macOS: [setup/setup-macos.command](../../setup/setup-macos.command) をダブルクリック
- Linux: [setup/setup-linux.sh](../../setup/setup-linux.sh) を実行

## 2) macOS/Linux で permission denied が出る場合

プロジェクトルートのターミナルで一度だけ実行してください：

```bash
chmod +x setup/setup-macos.command setup/setup-linux.sh
```

その後に実行：

```bash
./setup/setup-macos.command
# または
./setup/setup-linux.sh
```

## 3) 最初の演習を実行

```bash
python exercises/cw1/01_tax_income/starter.py
```

## 4) 任意：テストを実行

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

## 5) よくある問題

- Python が見つからない：
  Python 3 をインストールしてから、セットアップスクリプトを再実行してください。
- pip install が失敗する：
  ネットワーク接続を確認して再実行してください。
- Windows PowerShell でアクティベーションがブロックされる：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

その後、セットアップを再実行してください。
