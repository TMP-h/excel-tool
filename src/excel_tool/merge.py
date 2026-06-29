"""
合并模块 — 将多个 Excel 文件纵向拼接为一个文件。

支持两种输入方式:
  1. 扫描整个目录 (glob 匹配)
  2. 直接传入文件列表
"""
from pathlib import Path
import pandas as pd


def merge_by_directory(input_dir, output, pattern="*.xls*", recursive=False):
    """
    合并指定目录下所有匹配的 Excel 文件。

    Args:
        input_dir: 目录路径
        output:    输出文件路径
        pattern:   文件通配符，默认 *.xls* (匹配 .xls / .xlsx)
        recursive: 是否递归搜索子目录
    """
    # rglob = recursive glob, glob = 仅当前层
    files = sorted(Path(input_dir).rglob(pattern) if recursive else Path(input_dir).glob(pattern))
    if not files:
        print(f"未在目录中找到匹配的文件: {input_dir} ({pattern})")
        return False
    return _merge_files(files, output)


def merge_by_filelist(file_paths, output):
    """
    合并指定的文件列表。

    Args:
        file_paths: 文件路径列表 (字符串或 Path)
        output:     输出文件路径
    """
    files = [Path(p) for p in file_paths]
    return _merge_files(files, output)


def _merge_files(files, output):
    """
    内部方法: 循环读取每个 Excel 文件，拼接后写出。
    """
    dfs = []
    for f in files:
        try:
            # 只读取第一个工作表 (sheet_name=0)，所有列按字符串读入 (dtype=str)
            df = pd.read_excel(f, sheet_name=0, dtype=str)
            # 在开头插入一列 "来源文件"，标记数据来自哪个文件
            df.insert(0, "来源文件", f.name)
            dfs.append(df)
        except Exception as e:
            print(f"读取失败: {f} — {e}")

    if not dfs:
        print("没有成功读取任何文件")
        return False

    # 按行纵向拼接，忽略原索引重新编号
    result = pd.concat(dfs, ignore_index=True)
    result.to_excel(output, index=False)
    print(f"合并完成！共合并 {len(files)} 个文件，输出: {output}")
    return True
