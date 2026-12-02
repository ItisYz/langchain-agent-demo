from langchain.tools import tool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

wikipedia_api = WikipediaAPIWrapper(
    lang="zh",  # 中文维基
    top_k_results=2,
    doc_content_chars_max=1000
)
wikipedia_tool = WikipediaQueryRun(api_wrapper=wikipedia_api)

@tool
def wikipedia_search(query: str) -> str:
    """
    在维基百科中搜索知识类问题。
    适用于查询人物、历史事件、科学概念、地理知识等事实性信息。
    输入是搜索关键词。
    """
    try:
        result = wikipedia_tool.run(query)
        return result
    except Exception as e:
        return f"维基百科查询失败: {str(e)}"
