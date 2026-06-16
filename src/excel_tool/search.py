import pandas as pd


def search_by_value(filepath, column, value, sheet=0, exact=True):
    df = pd.read_excel(filepath, sheet_name=sheet, dtype=str)
    df = df.fillna("")

    if exact:
        result = df[df[column] == value]
    else:
        result = df[df[column].str.contains(value, case=False, na=False)]

    return result


def search_by_query(filepath, query_expr, sheet=0):
    df = pd.read_excel(filepath, sheet_name=sheet, dtype=str)
    df = df.fillna("")
    try:
        result = df.query(query_expr, engine="python")
    except Exception as e:
        print(f"查询表达式错误: {e}")
        return df.iloc[0:0]
    return result


def show_results(result, max_rows=50):
    if result.empty:
        print("未找到匹配结果")
        return

    print(f"\n找到 {len(result)} 条匹配记录:\n")
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)
    pd.set_option("display.max_colwidth", 40)
    print(result.head(max_rows).to_string(index=False))

    if len(result) > max_rows:
        print(f"\n... 还有 {len(result) - max_rows} 条记录未显示")
