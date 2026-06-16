"""
构建 Windows 7 兼容的单文件 .exe 可执行文件。

在 Windows 7 上使用:
    1. 安装 Python 3.8 (最后一个支持 Win7 的版本)
       https://www.python.org/downloads/release/python-3810/

    2. 安装依赖:
       pip install pandas==2.0.3 openpyxl==3.1.5 pyinstaller==6.21.0

    3. 打包:
       python build_exe.py

    4. 在 dist/excel-tool.exe 获取可执行文件
"""

import os
import sys
import subprocess

work_dir = os.path.dirname(os.path.abspath(__file__))
entry = os.path.join(work_dir, "src", "excel_tool", "cli.py")
dist_dir = os.path.join(work_dir, "dist")
build_dir = os.path.join(work_dir, "build")

cmd = [
    sys.executable, "-m", "PyInstaller",
    "--onefile",
    "--name", "excel-tool",
    "--distpath", dist_dir,
    "--workpath", build_dir,
    "--specpath", work_dir,
    "--hidden-import", "pandas",
    "--hidden-import", "openpyxl",
    entry,
]

print("Running:", " ".join(cmd))
subprocess.check_call(cmd)
print(f"\n构建完成! 可执行文件位于: {os.path.join(dist_dir, 'excel-tool.exe')}")
