# LangChain 智能体（Agent）项目 Demo

基于 LangChain v0.1+ 架构构建的多功能智能体 Demo，采用 OpenAI Tools 模式实现 ReAct 推理框架，支持大模型自主判断、调度工具完成复杂任务。

## ✨ 功能特性
- 🧠 **ReAct 智能推理**：模型自主分析问题、选择工具、迭代思考并生成最终答案
- 🛠️ **4 款内置常用工具**：数学计算器、Python 代码沙盒、维基百科检索、网络搜索
- 💬 **多轮对话支持**：自带上下文记忆，支持连续追问与多步推理
- 🔍 **思考链可视化**：开启 verbose 模式可查看完整 Thought/Action/Observation 过程
- 🧩 **模块化设计**：工具与主体解耦，新增工具仅需编写函数与描述
- ⚙️ **安全可控**：内置最大迭代次数限制，防止无限循环调用

## 📋 环境要求
| 依赖项 | 版本要求 | 说明 |
|--------|----------|------|
| Python | 3.9 / 3.10 / 3.11 | **推荐 3.10.x**，兼容性最佳 |
| LangChain | >= 0.1.0 | 采用 v0.1 新包结构（langchain + langchain-openai + langchain-community） |
| 大模型 | GPT-3.5-turbo 及以上 | 需具备 Function Calling 能力 |

> ⚠️ 不推荐使用 Python 3.12，部分第三方依赖（duckduckgo-search、部分 langchain-community 组件）存在兼容问题；Python 3.8 及以下版本不支持 LangChain 0.1+ 语法。

## 📁 项目结构
```
langchain-agent-demo/
├── main.py              # 主程序入口 & 交互循环
├── agent_setup.py       # Agent 初始化与提示词配置
├── tools/
│   ├── **init**.py      # 工具统一导出
│   ├── calculator.py    # 数学计算器工具
│   ├── python_repl.py   # Python 代码执行工具
│   ├── wikipedia_tool.py # 维基百科检索工具
│   └── search_tool.py   # 网络搜索工具
├── requirements.txt     # 依赖清单
├── .env                 # 环境变量（需自行创建）
└── README.md
```

## 🚀 快速开始

### 1. 安装依赖
建议使用虚拟环境安装：
```bash
# 创建虚拟环境（可选，推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置环境变量

在项目根目录创建 `.env` 文件，填入你的 API Key：

```
OPENAI_API_KEY=sk-你的OpenAI密钥
```

### 3. 运行项目

```
python main.py
```

启动后即可在终端与智能体对话，输入 `exit` 退出。

## 🛠️ 内置工具说明

表格

| 工具名称 | 适用场景 | 示例输入 |
| --- | --- | --- |
| calculator | 基础数学运算、公式计算、三角函数、对数等 | "计算 2^10 + sin (pi/4)" |
| python_executor | 复杂算法、数据处理、列表生成、模拟运算 | "用 Python 生成前 30 项斐波那契数列" |
| wikipedia_search | 人物、历史、科学概念、地理等事实性知识 | "介绍一下光合作用的原理" |
| web_search | 实时新闻、最新数据、近期事件、产品信息 | "2024 年诺贝尔物理学奖得主是谁" |

> 
> 智能体通过工具的 docstring 自动判断使用场景，无需手动指定工具。

## 🧪 测试示例

运行后可尝试以下问题，观察工具调度效果：

1. 纯计算：`12345 的平方根是多少？保留 4 位小数`
2. 代码执行：`写一段 Python 代码，输出 100 以内的所有质数`
3. 知识查询：`爱因斯坦的主要成就有哪些？`
4. 实时信息：`当前杭州的气温是多少？`
5. 多工具组合：`地球的质量是多少？根据万有引力公式计算地表重力加速度`

## 📦 依赖清单（requirements.txt）

```
langchain>=0.1.0
langchain-openai>=0.0.5
langchain-community>=0.0.10
duckduckgo-search>=4.4.0
wikipedia>=1.4.0
python-dotenv>=1.0.0
```

## 🔧 扩展指南

### 添加新工具

在 `tools/` 目录下新建文件，使用 `@tool` 装饰器编写函数，并补充清晰的 docstring：

```
from langchain.tools import tool

@tool
def your_tool_name(param: str) -> str:
    """这里写工具的功能描述，Agent 会根据这段文字决定是否调用。"""
    # 工具逻辑
    return "结果"
```

随后在 `tools/__init__.py` 中加入该工具即可。

### 替换为本地开源模型

将 `agent_setup.py` 中的 `ChatOpenAI` 替换为 `ChatOllama` 即可接入本地模型（如 Llama3、Qwen 等），需模型支持 Function Calling。

## ⚠️ 注意事项

1. **API 安全**：请勿将 `.env` 文件提交到公开仓库，已包含在默认 .gitignore 逻辑中
2. **代码执行**：Python REPL 运行在本地环境，请勿执行不可信代码
3. **调用限制**：默认最多迭代 5 次工具调用，可在 `agent_setup.py` 中修改 `max_iterations`
4. **搜索服务**：DuckDuckGo 为免费公共搜索服务，稳定性有限；生产环境建议替换为 Tavily、SerpAPI 等商业搜索 API

## 📄 开源协议

MIT License