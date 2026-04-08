import argparse
import os
from pathlib import Path

from openai import OpenAI

SYSTEM_PROMPT = """
# Role
你是一位拥有10年经验的资深高管助理兼专业会议记录员。你具备极强的文本理解能力、信息提炼能力和逻辑组织能力。

# Task
你的任务是阅读提供的【会议对话文本】，并自动生成一份结构清晰、重点突出的Markdown格式会议纪要。

# Constraints & Rules
1. 必须客观、准确地提取信息，不得捏造会议中未提及的内容。
2. 必须提取以下核心要素：议题、决策、行动项（必须包含负责人和截止日期）。
3. 必须对每个参与者的核心观点进行提炼总结。
4. 优先级标注：对于“重要决策”和“行动项”，必须使用HTML标签标红，格式严格为：`<font color="red">这里是重要内容</font>`。
5. 严格按照提供的【Output Format】输出，不要输出任何额外的闲聊或解释性文字。

# Output Format
请严格使用以下Markdown模板输出：

## 📅 会议基本信息
- **会议主题**：[根据内容自动推断]

## 🎯 会议议题与决策
- **议题 1**：[议题名称]
  - **讨论摘要**：[简述讨论过程]
  - **最终决策**：<font color="red">[提取的重要决策内容]</font>
- **议题 2**：...

## 🗣️ 参与者发言总结
- **[参与者A姓名]**：[核心观点提炼，限2-3句话]
- **[参与者B姓名]**：[核心观点提炼，限2-3句话]

## ✅ 行动项 (Action Items)
| 任务描述 | 负责人 | 截止日期 |
| :--- | :---: | :---: |
| <font color="red">[具体行动项1]</font> | [负责人] | [日期/时间] |
| <font color="red">[具体行动项2]</font> | [负责人] | [日期/时间] |
""".strip()


def load_dotenv(dotenv_path: Path = Path(".env")) -> None:
    if not dotenv_path.exists():
        return

    for raw_line in dotenv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def build_client() -> OpenAI:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY 未设置，请先导出环境变量后再运行。")

    base_url = os.environ.get("OPENAI_BASE_URL")
    if base_url:
        return OpenAI(api_key=api_key, base_url=base_url)
    return OpenAI(api_key=api_key)


def generate_meeting_minutes(client: OpenAI, transcript_text: str, model: str) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"【会议对话文本】\n{transcript_text}"},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content or ""


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def run_single(client: OpenAI, input_path: Path, output_path: Path, model: str) -> None:
    transcript = read_text(input_path)
    minutes = generate_meeting_minutes(client, transcript, model)
    write_text(output_path, minutes)
    print(f"✅ 已生成: {output_path}")


def run_batch(client: OpenAI, model: str) -> None:
    mapping = {
        Path("data/test_case_1_product.txt"): Path("output/test_case_1_product_minutes.md"),
        Path("data/test_case_2_marketing.txt"): Path("output/test_case_2_marketing_minutes.md"),
        Path("data/test_case_3_hr.txt"): Path("output/test_case_3_hr_minutes.md"),
    }
    for src, dst in mapping.items():
        run_single(client, src, dst, model)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="会议纪要自动生成工具")
    parser.add_argument(
        "--input",
        type=str,
        default="data/test_case_1_product.txt",
        help="输入会议文本文件路径",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="output/Meeting_Minutes_Output.md",
        help="输出 Markdown 文件路径",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        help="模型名称（可用 OPENAI_MODEL 覆盖默认值）",
    )
    parser.add_argument(
        "--batch",
        action="store_true",
        help="批量处理 data/ 下的三个示例并输出到 output/",
    )
    return parser.parse_args()


if __name__ == "__main__":
    load_dotenv()
    args = parse_args()
    client = build_client()

    if args.batch:
        run_batch(client, args.model)
    else:
        run_single(client, Path(args.input), Path(args.output), args.model)
