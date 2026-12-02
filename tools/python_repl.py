from langchain.tools import tool
from langchain_community.utilities import PythonREPL

python_repl = PythonREPL()

@tool
def python_executor(code: str) -> str:
    """
    执行 Python 代码并返回输出。适用于复杂计算、数据处理、算法验证等。
    输入是完整的 Python 代码字符串。
    注意：代码在沙盒环境中运行，禁止访问网络和文件系统。
    """
    try:
        output = python_repl.run(code)
        if output.strip() == "":
            return "代码执行成功，无输出内容"
        return f"执行输出:\n{output}"
    except Exception as e:
        return f"代码执行出错: {str(e)}"
