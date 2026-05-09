# 使用指南（中文）

## 1. 克隆并初始化

1. 克隆仓库
2. 创建虚拟环境
3. 安装依赖

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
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

`legacy/` 目录保留了你原始课程练习的迁移版本，便于对照学习。
