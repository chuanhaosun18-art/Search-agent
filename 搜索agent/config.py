"""配置文件"""

# DeepSeek API 配置
DEEPSEEK_API_KEY = "your-deepseek-api-key-here"
DEEPSEEK_BASE_URL = "https://api.deepseek.com"
DEEPSEEK_MODEL = "deepseek-chat"

# SerpAPI 配置（基于 Google 搜索）
SERPAPI_KEY = "your-serpapi-key-here"

# Agent 配置
MAX_REACT_STEPS = 6       # 最大推理轮次
SEARCH_MAX_RESULTS = 3    # 每次搜索返回条数（3条够用且更快）

# LLM 参数
TEMPERATURE = 0.0
MAX_TOKENS = 2048
