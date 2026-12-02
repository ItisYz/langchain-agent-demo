from langchain.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

search = DuckDuckGoSearchRun()

@tool
def web_search(query: str) -> str:
    """
    使用 DuckDuckGo 搜索引擎查询互联网信息。
    适用于查询实时新闻、最新数据、产品信息等维基百科没有的内容。
    输入是搜索关键词。
    """
    try:
        result = search.run(query)
        return result
    except Exception as e:
        return f"搜索出错: {str(e)}"
