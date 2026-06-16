from pathlib import Path
import pandas as pd


def merge_by_directory(input_dir, output, pattern="*.xls*", recursive=False):
    files = sorted(Path(input_dir).rglob(pattern) if recursive else Path(input_dir).glob(pattern))
    if not files:
        print(f"未在目录中找到匹配的文件: {input_dir} ({pattern})")
        return False
    return _merge_files(files, output)


def merge_by_filelist(file_paths, output):
    files = [Path(p) for p in file_paths]
    return _merge_files(files, output)


def _merge_files(files, output):
    dfs = []
    for f in files:
        try:
            df = pd.read_excel(f, sheet_name=0, dtype=str)
            df.insert(0, "来源文件", f.name)
            dfs.append(df)
        except Exception as e:
            print(f"读取失败: {f} — {e}")

    if not dfs:
        print("没有成功读取任何文件")
        return False

    result = pd.concat(dfs, ignore_index=True)
    result.to_excel(output, index=False)
    print(f"合并完成！共合并 {len(files)} 个文件，输出: {output}")
    return True
