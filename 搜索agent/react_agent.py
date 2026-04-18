"""ReAct Agent 核心：Thought / Action / Observation 循环"""

import re
from datetime import date
from llm import chat
from tools import web_search
from config import MAX_REACT_STEPS


def _build_system_prompt() -> str:
    today = date.today().isoformat()  # e.g. 2026-04-03
    return f"""你是一个智能搜索助手，使用 ReAct（Reasoning + Acting）框架来回答用户问题。

## 当前日期
{today}

## 工作流程
你需要通过多步推理来回答问题。每一步，你必须严格按以下格式输出：

Thought: <你的思考过程。分析当前已知信息，判断是否需要搜索更多内容，决定下一步行动>
Action: <执行的动作，只能是以下两种之一>

## 可用动作
1. search[查询关键词] — 搜索互联网获取信息。关键词要精准、具体。
2. finish[最终答案] — 当你收集到足够信息后，给出完整的最终答案。

## 规则
- 每次只输出一个 Thought 和一个 Action，然后等待 Observation
- 搜索关键词要精准，避免过于宽泛
- 如果一次搜索结果不够，可以换关键词再搜
- 当信息足够回答问题时，立即使用 finish 输出答案
- finish 中的答案要完整、有条理、信息准确
- 如果问题不需要搜索（如简单计算、常识问题），可以直接 finish
- 尽量在1-3轮内完成搜索，不要过度搜索

## 示例
用户问题：Python 3.12 有什么新特性？

Thought: 我需要搜索 Python 3.12 的新特性来给出准确的回答。
Action: search[Python 3.12 新特性]

（等待搜索结果后继续推理...）"""


def parse_action(text: str) -> tuple[str, str]:
    """从 LLM 输出中解析 Action。

    Returns:
        (action_type, action_input) 例如 ("search", "查询词") 或 ("finish", "最终答案")
    """
    # 匹配 Action: search[...] 或 Action: finish[...]
    match = re.search(r"Action:\s*(search|finish)\[(.+?)\]", text, re.DOTALL)
    if match:
        return match.group(1), match.group(2).strip()

    # 兜底：如果 LLM 没有严格遵循格式，尝试宽松匹配
    match = re.search(r"Action:\s*(search|finish)\s*[\[【](.+?)[\]】]", text, re.DOTALL)
    if match:
        return match.group(1), match.group(2).strip()

    # 如果仍无法解析，当作直接回答
    return "finish", text


def parse_thought(text: str) -> str:
    """从 LLM 输出中提取 Thought 部分。"""
    match = re.search(r"Thought:\s*(.+?)(?=Action:|$)", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return ""


def _truncate_observation(text: str, max_len: int = 800) -> str:
    """压缩搜索结果，减少传给 LLM 的 token 数。"""
    if len(text) <= max_len:
        return text
    return text[:max_len] + "\n...(结果已截断)"


class ReActAgent:
    """ReAct 搜索 Agent"""

    def __init__(self, on_step=None, on_chunk=None):
        """
        Args:
            on_step: 回调函数 on_step(step_type, content, step_num)
                     step_type: "thought" | "action" | "observation" | "answer"
            on_chunk: 流式输出回调 on_chunk(text_chunk)，实时显示 LLM 生成
        """
        self.on_step = on_step or (lambda *_: None)
        self.on_chunk = on_chunk

    def run(self, question: str) -> str:
        """运行 ReAct 循环回答用户问题。

        Args:
            question: 用户问题

        Returns:
            最终回答文本
        """
        messages: list[dict[str, str]] = [
            {"role": "system", "content": _build_system_prompt()},
            {"role": "user", "content": question},
        ]

        for step in range(1, MAX_REACT_STEPS + 1):
            # 流式调用 LLM，实时输出
            self.on_step("streaming_start", "", step)
            response = chat(messages, stream=True, on_chunk=self.on_chunk)
            self.on_step("streaming_end", "", step)

            # 解析 Thought
            thought = parse_thought(response)
            if thought:
                self.on_step("thought", thought, step)

            # 解析 Action
            action_type, action_input = parse_action(response)

            if action_type == "finish":
                self.on_step("answer", action_input, step)
                return action_input

            # 执行搜索
            self.on_step("action", f"search[{action_input}]", step)
            observation = web_search(action_input)
            self.on_step("observation", observation, step)

            # 压缩搜索结果后追加到对话历史，减少后续轮次的 token
            messages.append({"role": "assistant", "content": response})
            messages.append({"role": "user", "content": f"Observation: {_truncate_observation(observation)}"})

        # 超过最大轮次，强制总结
        messages.append({
            "role": "user",
            "content": "你已经进行了多轮搜索。请根据已有信息，立即使用 Action: finish[你的答案] 给出最终回答。",
        })
        self.on_step("streaming_start", "", MAX_REACT_STEPS)
        response = chat(messages, stream=True, on_chunk=self.on_chunk)
        self.on_step("streaming_end", "", MAX_REACT_STEPS)
        _, answer = parse_action(response)
        self.on_step("answer", answer, MAX_REACT_STEPS)
        return answer
