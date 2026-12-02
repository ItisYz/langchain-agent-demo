from .calculator import calculator
from .python_repl import python_executor
from .wikipedia_tool import wikipedia_search
from .search_tool import web_search

def get_all_tools():
    """返回所有可用工具列表"""
    return [
        calculator,
        python_executor,
        wikipedia_search,
        web_search
    ]

__all__ = ["get_all_tools", "calculator", "python_executor", "wikipedia_search", "web_search"]
