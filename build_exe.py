"""
使用 PyInstaller 构建单文件可执行文件。

Windows 7 构建步骤:
    1. 安装 Python 3.8.10 (https://www.python.org/downloads/release/python-3810/)
    2. pip install pandas==2.0.3 openpyxl==3.1.5 pyinstaller==6.21.0
    3. python build_exe.py
    4. 输出: dist/excel-tool.exe

Linux 构建:
    pip install pyinstaller
    python build_exe.py
    输出: dist/excel-tool
"""
import os
import sys
import subprocess

# 项目根目录
work_dir = os.path.dirname(os.path.abspath(__file__))
entry = os.path.join(work_dir, "src", "excel_tool", "cli.py")
dist_dir = os.path.join(work_dir, "dist")
build_dir = os.path.join(work_dir, "build")

cmd = [
    sys.executable, "-m", "PyInstaller",
    "--onefile",                          # 打包成单文件
    "--name", "excel-tool",               # 输出文件名
    "--distpath", dist_dir,               # 输出目录
    "--workpath", build_dir,              # 临时构建目录
    "--specpath", work_dir,               # spec 文件存放位置
    "--hidden-import", "pandas",          # 确保 pandas 被包含
    "--hidden-import", "openpyxl",        # 确保 openpyxl 被包含
    entry,
]

print("Running:", " ".join(cmd))
subprocess.check_call(cmd)
print(f"\n构建完成! 可执行文件位于: {os.path.join(dist_dir, 'excel-tool')}")
