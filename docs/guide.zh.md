# 使用指南（中文）

## 1. 克隆并初始化

1. 克隆仓库
2. 创建虚拟环境
3. 安装依赖

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

如果 PowerShell 阻止激活，请先执行一次：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 2. 推荐学习路径

1. 先做 `exercises/cw1/01_tax_income`
2. 再做 `exercises/cw2/*`
3. 最后做 `exercises/cw3/*`

每道题都按下面流程：

1. 阅读 `prompt.md`
2. 完成 `starter.py` 或 `starter.html`
3. 对照 `solution.py` 或 `solution.html`

## 3. 运行测试

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_*.py"
```

## 4. 原始作业代码

本仓库仅保留可开源发布的练习与模块。

迁移说明请查看：

- `docs/migration_map.md`
- `docs/migration_notes.md`

## 5. 许可证

本项目采用 MIT License，详见 `LICENSE`。
