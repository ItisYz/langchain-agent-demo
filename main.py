import os
from dotenv import load_dotenv
from agent_setup import create_agent


def main():
    # 加载环境变量
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        print("请在 .env 文件中设置 OPENAI_API_KEY")
        return

    # 创建 Agent
    agent = create_agent(api_key)

    print("=" * 50)
    print("LangChain 智能体 Demo - 支持工具：")
    print("1. 计算器 (calculator)")
    print("2. Python 代码执行 (python_executor)")
    print("3. 维基百科检索 (wikipedia_search)")
    print("4. 网络搜索 (web_search)")
    print("=" * 50)
    print("输入 'exit' 退出\n")

    chat_history = []

    while True:
        user_input = input("你: ").strip()

        if user_input.lower() in ["exit", "quit", "退出"]:
            print("再见！")
            break

        if not user_input:
            continue

        try:
            # 调用 Agent
            result = agent.invoke({
                "input": user_input,
                "chat_history": chat_history
            })

            print(f"\n助手: {result['output']}\n")

            # 保存对话历史
            chat_history.append(("human", user_input))
            chat_history.append(("ai", result["output"]))

        except Exception as e:
            print(f"\n出错了: {str(e)}\n")


if __name__ == "__main__":
    main()
