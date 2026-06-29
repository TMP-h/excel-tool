"""
命令行入口 — 解析用户输入的命令并分发给 merge 或 search 模块。

支持两种启动方式：
  - python -m excel_tool        (作为模块运行)
  - excel-tool                   (安装后作为命令运行)
  - PyInstaller 打包后的单文件   (独立可执行文件)
"""
import argparse
import sys
import os

# 兼容 PyInstaller 打包后的运行环境（打包后没有父包，无法使用相对导入）
try:
    from . import merge, search
except ImportError:
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import excel_tool.merge as merge
    import excel_tool.search as search


def main():
    # 主解析器，定义两个子命令: merge / search
    parser = argparse.ArgumentParser(
        description="Excel 文件合并与查询工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 合并目录下所有 Excel 文件
  excel-tool merge -i ./data -o result.xlsx

  # 合并多个指定文件
  excel-tool merge -f a.xlsx b.xlsx c.xlsx -o result.xlsx

  # 按列值精确查找
  excel-tool search -f data.xlsx -c 姓名 -v 张三

  # 按列值模糊查找
  excel-tool search -f data.xlsx -c 地址 -v 北京 --fuzzy

  # 用 pandas 表达式查询
  excel-tool search -f data.xlsx -q "年龄 > '30' and 城市 == '上海'"
        """,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # ---------- merge 子命令 ----------
    merge_p = sub.add_parser("merge", help="合并多个 Excel 文件")
    # 互斥参数: 只能选 -i(目录) 或 -f(文件列表)
    group = merge_p.add_mutually_exclusive_group(required=True)
    group.add_argument("-i", "--input-dir", help="输入目录（合并目录下所有 Excel）")
    group.add_argument("-f", "--files", nargs="+", help="指定要合并的文件列表")
    merge_p.add_argument("-o", "--output", default="merged_result.xlsx", help="输出文件路径")
    merge_p.add_argument("--recursive", action="store_true", help="递归搜索子目录")
    merge_p.add_argument("--pattern", default="*.xls*", help="文件匹配模式 (默认: *.xls*)")

    # ---------- search 子命令 ----------
    search_p = sub.add_parser("search", help="在 Excel 文件中搜索数据")
    search_p.add_argument("-f", "--file", required=True, help="要搜索的 Excel 文件")
    search_p.add_argument("-s", "--sheet", default=0, help="工作表名称或索引 (默认: 0 第一个)")
    search_p.add_argument("-c", "--column", help="要搜索的列名")
    search_p.add_argument("-v", "--value", help="要搜索的值")
    search_p.add_argument("-q", "--query", help="pandas 查询表达式 (如: '年龄 > \"30\"')")
    search_p.add_argument("--fuzzy", action="store_true", help="模糊匹配（包含搜索）")
    search_p.add_argument("--max-rows", type=int, default=50, help="最多显示行数")

    args = parser.parse_args()

    # ---------- 路由分发 ----------
    if args.command == "merge":
        if args.input_dir:
            merge.merge_by_directory(args.input_dir, args.output, args.pattern, args.recursive)
        else:
            merge.merge_by_filelist(args.files, args.output)

    elif args.command == "search":
        # 两种搜索方式: 表达式查询 (-q) 或 列值查询 (-c + -v)
        if args.query:
            result = search.search_by_query(args.file, args.query, args.sheet)
        elif args.column and args.value:
            result = search.search_by_value(args.file, args.column, args.value, args.sheet, exact=not args.fuzzy)
        else:
            print("请指定 -c/-v (按列搜索) 或 -q (表达式搜索)")
            sys.exit(1)
        search.show_results(result, args.max_rows)


if __name__ == "__main__":
    main()
