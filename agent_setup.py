from langchain_openai import ChatOpenAI
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools import get_all_tools

def create_agent(openai_api_key: str, model: str = "gpt-3.5-turbo") -> AgentExecutor:
    """
    创建并返回 LangChain Agent 执行器
    """
    # 初始化 LLM
    llm = ChatOpenAI(
        model=model,
        temperature=0,
        api_key=openai_api_key
    )

    # 获取所有工具
    tools = get_all_tools()

    # 构建提示词模板
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个能力强大的智能助手，可以使用多种工具来解决用户问题。"
                   "请先分析问题，选择最合适的工具来获取答案。"
                   "如果需要计算，使用 calculator；"
                   "如果需要运行代码，使用 python_executor；"
                   "如果是知识性问题，优先使用 wikipedia_search；"
                   "如果需要实时或最新信息，使用 web_search。"
                   "回答要简洁准确。"),
        MessagesPlaceholder("chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),
    ])

    # 创建 Agent
    agent = create_openai_tools_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )

    # 创建执行器
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,  # 显示思考过程
        handle_parsing_errors=True,
        max_iterations=5
    )

    return agent_executor
