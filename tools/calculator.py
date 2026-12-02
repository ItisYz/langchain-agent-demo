from langchain.tools import tool
import math

@tool
def calculator(expression: str) -> str:
    """
    执行数学计算。输入必须是合法的 Python 数学表达式字符串。
    支持：加减乘除、幂运算、三角函数、对数等 math 模块函数。
    示例输入："2 * pi * 10" 或 "sin(3.14/2) + log(100, 10)"
    """
    try:
        # 安全的命名空间，只允许 math 模块
        safe_namespace = {name: getattr(math, name) for name in dir(math) if not name.startswith('_')}
        safe_namespace['pi'] = math.pi
        safe_namespace['e'] = math.e
        result = eval(expression, {"__builtins__": {}}, safe_namespace)
        return f"计算结果: {result}"
    except Exception as e:
        return f"计算出错: {str(e)}"
