"""
搜索模块 — 在 Excel 文件中查找数据。

支持三种搜索方式:
  1. 列值精确匹配
  2. 列值模糊匹配 (包含)
  3. pandas query 表达式
"""
import pandas as pd


def search_by_value(filepath, column, value, sheet=0, exact=True):
    """
    按列值搜索。

    Args:
        filepath: Excel 文件路径
        column:   列名
        value:    要搜索的值
        sheet:    工作表名称或索引
        exact:    精确匹配 True / 模糊匹配 False
    """
    df = pd.read_excel(filepath, sheet_name=sheet, dtype=str)
    df = df.fillna("")                      # 空值填充为空字符串，避免匹配失败

    if exact:
        result = df[df[column] == value]                         # 精确等于
    else:
        result = df[df[column].str.contains(value, case=False, na=False)]  # 包含 (忽略大小写)

    return result


def search_by_query(filepath, query_expr, sheet=0):
    """
    使用 pandas query 表达式搜索。类似 SQL WHERE 语法。

    示例:  "年龄 > '30' and 城市 == '上海'"

    Args:
        filepath:    Excel 文件路径
        query_expr:  查询表达式字符串
        sheet:       工作表名称或索引
    """
    df = pd.read_excel(filepath, sheet_name=sheet, dtype=str)
    df = df.fillna("")
    try:
        # engine="python" 支持更丰富的表达式语法
        result = df.query(query_expr, engine="python")
    except Exception as e:
        print(f"查询表达式错误: {e}")
        return df.iloc[0:0]        # 出错时返回空 DataFrame
    return result


def show_results(result, max_rows=50):
    """
    在终端中显示搜索结果。

    Args:
        result:   pandas DataFrame
        max_rows: 最多显示行数
    """
    if result.empty:
        print("未找到匹配结果")
        return

    print(f"\n找到 {len(result)} 条匹配记录:\n")
    # 调整 pandas 显示选项，确保表格在终端完整输出
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)
    pd.set_option("display.max_colwidth", 40)
    print(result.head(max_rows).to_string(index=False))

    if len(result) > max_rows:
        print(f"\n... 还有 {len(result) - max_rows} 条记录未显示")
