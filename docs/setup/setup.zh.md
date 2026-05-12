# 快速启动（新手友好）

这是开始使用本项目的最快方式。

## 1）一键配置

- Windows：双击 [setup/setup-windows.bat](../../setup/setup-windows.bat)
- macOS：双击 [setup/setup-macos.command](../../setup/setup-macos.command)
- Linux：运行 [setup/setup-linux.sh](../../setup/setup-linux.sh)

## 2）如果 macOS/Linux 提示 permission denied

在项目根目录终端先执行一次：

```bash
chmod +x setup/setup-macos.command setup/setup-linux.sh
```

然后运行：

```bash
./setup/setup-macos.command
# 或
./setup/setup-linux.sh
```

## 3）开始第一题

```bash
python exercises/cw1/01_tax_income/starter.py
```

## 4）可选：运行测试

### Windows（cmd）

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

## 5）常见问题

- 找不到 Python：
  先安装 Python 3，再重新运行脚本。
- pip 安装失败：
  检查网络连接后重试。
- Windows PowerShell 阻止激活：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

然后重新运行配置脚本。
