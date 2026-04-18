"""DeepSeek LLM 封装，兼容 OpenAI 接口"""

from typing import Callable, Sequence
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL, TEMPERATURE, MAX_TOKENS


client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)


def chat(
    messages: Sequence[ChatCompletionMessageParam],
    stream: bool = True,
    on_chunk: Callable[[str], None] | None = None,
) -> str:
    """调用 DeepSeek Chat API。

    Args:
        messages: OpenAI 格式的消息列表
        stream: 是否流式输出
        on_chunk: 流式模式下，每收到一个文本片段的回调

    Returns:
        模型回复的完整文本
    """
    if not stream:
        response = client.chat.completions.create(
            model=DEEPSEEK_MODEL,
            messages=messages,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
        )
        return (response.choices[0].message.content or "").strip()

    # 流式输出：逐 chunk 回调 + 收集完整文本
    chunks: list[str] = []
    stream_response = client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=messages,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        stream=True,
    )
    for chunk in stream_response:
        delta = chunk.choices[0].delta
        if delta.content:
            chunks.append(delta.content)
            if on_chunk:
                on_chunk(delta.content)
    return "".join(chunks).strip()
