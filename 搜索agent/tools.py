"""搜索工具：SerpAPI（Google 搜索）"""

from serpapi import GoogleSearch
from config import SERPAPI_KEY, SEARCH_MAX_RESULTS


def web_search(query: str, max_results: int = SEARCH_MAX_RESULTS) -> str:
    """使用 SerpAPI (Google) 搜索并返回格式化结果。

    Args:
        query: 搜索关键词
        max_results: 返回结果条数

    Returns:
        格式化的搜索结果文本
    """
    try:
        search = GoogleSearch({
            "q": query,
            "api_key": SERPAPI_KEY,
            "num": max_results,
            "hl": "zh-CN",
        })
        data = search.get_dict()
    except Exception as e:
        return f"搜索出错: {e}"

    results = data.get("organic_results", [])
    if not results:
        return "未找到相关搜索结果。"

    formatted = []
    for i, r in enumerate(results[:max_results], 1):
        title = r.get("title", "无标题")
        snippet = r.get("snippet", "无摘要")
        link = r.get("link", "")
        formatted.append(f"[{i}] {title}\n    {snippet}\n    链接: {link}")

    return "\n\n".join(formatted)
