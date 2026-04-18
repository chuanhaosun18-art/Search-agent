"""ReAct 搜索 Agent — 命令行交互入口"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from react_agent import ReActAgent

console = Console()


def print_chunk(text: str):
    """流式输出：LLM 生成的每个片段实时打印。"""
    sys.stdout.write(text)
    sys.stdout.flush()


def print_step(step_type: str, content: str, step: int):
    """彩色输出每一步推理过程。"""
    if step_type == "streaming_start":
        console.print(f"\n[dim]── Step {step} LLM 思考中 ──[/dim]")

    elif step_type == "streaming_end":
        sys.stdout.write("\n")  # 流式输出结束后换行

    elif step_type == "thought":
        console.print(f"[bold yellow]💭 Thought:[/bold yellow] [yellow]{content}[/yellow]")

    elif step_type == "action":
        console.print(f"[bold blue]🔍 Action:[/bold blue] [blue]{content}[/blue]")

    elif step_type == "observation":
        console.print(f"[bold green]📋 Observation:[/bold green]")
        if len(content) > 1500:
            content = content[:1500] + "\n... (结果已截断)"
        console.print(f"[dim green]{content}[/dim green]")

    elif step_type == "answer":
        console.print()
        console.print(Panel(
            Markdown(content),
            title="✅ 最终回答",
            border_style="bright_white",
            padding=(1, 2),
        ))


def main():
    console.print(Panel(
        "[bold]ReAct 搜索 Agent[/bold]\n"
        "多步推理 · Thought/Action/Observation 循环\n"
        "输入问题，Agent 会自主搜索并综合回答\n"
        "输入 [bold red]quit[/bold red] 或 [bold red]exit[/bold red] 退出",
        border_style="cyan",
        padding=(1, 2),
    ))

    agent = ReActAgent(on_step=print_step, on_chunk=print_chunk)

    while True:
        console.print()
        try:
            question = console.input("[bold cyan]🙋 你的问题> [/bold cyan]").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if not question:
            continue
        if question.lower() in ("quit", "exit", "q"):
            break

        try:
            agent.run(question)
        except Exception as e:
            console.print(f"\n[bold red]❌ 出错: {e}[/bold red]")

    console.print("\n[dim]再见！👋[/dim]")


if __name__ == "__main__":
    main()
