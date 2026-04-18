# ReAct 搜索 Agent / ReAct Search Agent

[English](#english) | [中文](#中文)

---

## 中文

基于 ReAct (Reasoning + Acting) 框架的智能搜索 Agent，使用 DeepSeek LLM + SerpAPI 实现多步推理搜索。

### 功能特点

- **ReAct 框架**：通过 Thought → Action → Observation 循环进行多步推理
- **智能搜索**：自动判断搜索时机，精选关键词
- **流式输出**：实时显示 LLM 思考过程
- **Rich 美化**：终端输出彩色格式化

### 项目结构

```
搜索agent/
├── main.py        # 命令行交互入口
├── react_agent.py # ReAct Agent 核心逻辑
├── tools.py       # 搜索工具（SerpAPI）
├── llm.py         # DeepSeek LLM 封装
├── config.py      # 配置文件
└── requirements.txt
```

### 快速开始

#### 1. 克隆项目

```bash
git clone <your-repo-url>
cd 搜索agent
```

#### 2. 安装依赖

```bash
pip install -r requirements.txt
```

#### 3. 配置 API Key

编辑 `config.py`，填入你的 API Keys：

```python
# DeepSeek API 配置
DEEPSEEK_API_KEY = "your-deepseek-api-key"

# SerpAPI 配置
SERPAPI_KEY = "your-serpapi-key"
```

- [DeepSeek API Key 申请](https://platform.deepseek.com/)
- [SerpAPI 申请](https://serpapi.com/)

#### 4. 运行

```bash
python main.py
```

### 使用示例

```
🙋 你的问题> Python 3.12 有什么新特性？

── Step 1 LLM 思考中 ──
💭 Thought: 我需要搜索 Python 3.12 的新特性来给出准确的回答。
🔍 Action: search[Python 3.12 新特性]
📋 Observation: [...搜索结果...]
✅ 最终回答: [完整答案]
```

输入 `quit` 或 `exit` 退出。

### 配置说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `MAX_REACT_STEPS` | 最大推理轮次 | 6 |
| `SEARCH_MAX_RESULTS` | 每次搜索返回条数 | 3 |
| `TEMPERATURE` | LLM 温度参数 | 0.0 |
| `MAX_TOKENS` | 最大 token 数 | 2048 |

### 技术栈

- **LLM**: DeepSeek (兼容 OpenAI 接口)
- **搜索**: SerpAPI (Google 搜索)
- **终端**: Rich (彩色输出)

---

## English

An intelligent search agent based on the ReAct (Reasoning + Acting) framework, using DeepSeek LLM + SerpAPI for multi-step reasoning search.

### Features

- **ReAct Framework**: Multi-step reasoning through Thought → Action → Observation loop
- **Smart Search**: Automatically determines when to search, selects precise keywords
- **Streaming Output**: Real-time display of LLM thinking process
- **Rich UI**: Colorful terminal output

### Project Structure

```
search-agent/
├── main.py        # CLI entry point
├── react_agent.py # ReAct Agent core logic
├── tools.py       # Search tool (SerpAPI)
├── llm.py         # DeepSeek LLM wrapper
├── config.py      # Configuration file
└── requirements.txt
```

### Quick Start

#### 1. Clone the project

```bash
git clone <your-repo-url>
cd search-agent
```

#### 2. Install dependencies

```bash
pip install -r requirements.txt
```

#### 3. Configure API Keys

Edit `config.py` and add your API Keys:

```python
# DeepSeek API configuration
DEEPSEEK_API_KEY = "your-deepseek-api-key"

# SerpAPI configuration
SERPAPI_KEY = "your-serpapi-key"
```

- [Get DeepSeek API Key](https://platform.deepseek.com/)
- [Get SerpAPI Key](https://serpapi.com/)

#### 4. Run

```bash
python main.py
```

### Usage Example

```
🙋 Your question> What are the new features of Python 3.12?

── Step 1 LLM Thinking ──
💭 Thought: I need to search for Python 3.12 new features to give an accurate answer.
🔍 Action: search[Python 3.12 new features]
📋 Observation: [...search results...]
✅ Final Answer: [complete answer]
```

Type `quit` or `exit` to quit.

### Configuration

| Parameter | Description | Default |
|-----------|-------------|---------|
| `MAX_REACT_STEPS` | Max reasoning steps | 6 |
| `SEARCH_MAX_RESULTS` | Search results per query | 3 |
| `TEMPERATURE` | LLM temperature | 0.0 |
| `MAX_TOKENS` | Max tokens | 2048 |

### Tech Stack

- **LLM**: DeepSeek (OpenAI-compatible)
- **Search**: SerpAPI (Google Search)
- **Terminal**: Rich (Colorful output)

### License

MIT
