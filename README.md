# Excel-Tool

Excel 文件合并与查询工具。支持合并多个 Excel 文件为一个，也支持按列值或表达式搜索数据。

## 快速使用

### Linux 单文件版本（推荐）

```
./dist/excel-tool --help
```

把这个 `dist/excel-tool` 文件拷到任何 Linux 机器上直接运行，不需要安装 Python。

### 源码运行

```bash
pip install pandas openpyxl
python src/excel_tool/cli.py --help
```

## 合并功能

合并一个目录下所有 Excel 文件：

```bash
excel-tool merge -i ./报表文件夹 -o 合并结果.xlsx
```

合并指定的几个文件：

```bash
excel-tool merge -f 一月.xlsx 二月.xlsx 三月.xlsx -o 季度汇总.xlsx
```

> 合并时会自动在每个表前加一列"来源文件"，标记数据来自哪个文件。

## 搜索功能

精确匹配（列值完全相等）：

```bash
excel-tool search -f 数据.xlsx -c 姓名 -v 张三
```

模糊匹配（列值包含关键字）：

```bash
excel-tool search -f 数据.xlsx -c 地址 -v 北京 --fuzzy
```

条件表达式搜索：

```bash
excel-tool search -f 数据.xlsx -q "年龄 > '30' and 城市 == '上海'"
```

## 构建可执行文件

### Linux

```bash
pip install pyinstaller
python build_exe.py
# 生成 dist/excel-tool
```

### Windows 7

1. 安装 Python 3.8.10（最后一个支持 Win7 的版本）
2. 安装依赖：
   ```cmd
   pip install pandas==2.0.3 openpyxl==3.1.5 pyinstaller==6.21.0
   ```
3. 打包：
   ```cmd
   python build_exe.py
   ```
4. 生成 `dist/excel-tool.exe`，单文件，双击或命令行运行
