# ガイド（日本語）

## 1. クローンと環境構築

1. リポジトリをクローン
2. 仮想環境を作成
3. 依存関係をインストール

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

PowerShell で有効化がブロックされる場合:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 2. 学習ルート

1. `exercises/cw1/01_tax_income` から開始
2. 次に `exercises/cw2/*`
3. 最後に `exercises/cw3/*`

各課題の進め方：

1. `prompt.md` を読む
2. `starter.py` または `starter.html` を完成させる
3. `solution.py` または `solution.html` と比較する

## 3. テスト実行

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_*.py"
```

## 4. 旧コード

このリポジトリには、公開可能な演習とモジュールのみを収録しています。

移行の詳細は以下を参照してください：

- `docs/migration_map.md`
- `docs/migration_notes.md`

## 5. ライセンス

MIT License。`LICENSE` を参照してください。
