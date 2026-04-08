# AI Meeting Minutes Generator

这是一个会后能够自动化整理会议纪要的工具。

一个基于大模型 API 的会议纪要自动生成工具。输入会议对话文本，输出结构化的 Markdown 会议纪要，重点突出议题、决策和行动项。

## 项目亮点

- 结构化 System Prompt，输出稳定可控
- 强约束防幻觉：禁止捏造、必须包含负责人与截止日期
- 对重要决策与行动项使用 `<font color="red">...</font>` 标红
- 支持单文件处理与批量处理

## 目录结构

```text
.
├── README.md
├── main.py
├── prompt_design.md
├── requirements.txt
├── data/
│   ├── test_case_1_product.txt
│   ├── test_case_2_marketing.txt
│   └── test_case_3_hr.txt
└── output/
    ├── test_case_1_product_minutes.md
    ├── test_case_2_marketing_minutes.md
    └── test_case_3_hr_minutes.md
```

## 环境准备

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

配置环境变量（推荐 `.env`）：

```bash
cp .env.example .env
# 然后编辑 .env，填入你的 OPENAI_API_KEY
```

你也可以继续使用 shell 环境变量：

```bash
export OPENAI_API_KEY="你的API_KEY"
# 可选：兼容其他模型供应商
# export OPENAI_BASE_URL="https://api.deepseek.com/v1"
# export OPENAI_MODEL="deepseek-chat"
```

## 运行方式

### 1) 单文件生成

```bash
python main.py --input data/test_case_1_product.txt --output output/Meeting_Minutes_Output.md
```

### 2) 批量生成三个示例

```bash
python main.py --batch
```

## Prompt 设计说明

详见 `prompt_design.md`。

## 效果截图（占位）

> 你可以在这里放 2-3 张截图：
> 1) 终端运行 `python main.py --batch` 的输出
> 2) 生成后的 Markdown 纪要片段
> 3) `output/` 目录文件列表

示例占位：

```text
images/
├── run_batch_terminal.png
├── minutes_preview_case1.png
└── output_folder_view.png
```

## 评分点对照（作业展示建议）

| 评分维度 | 本项目体现 |
| :--- | :--- |
| 完整度 | 含代码、Prompt 设计、测试数据、输出示例、依赖说明 |
| 工程化 | 支持单文件/批量处理，目录结构清晰，`.env` 配置规范 |
| Prompt Engineering | 角色+约束+结构化输出模板，重点字段强制抽取 |
| 可复现性 | 提供 `requirements.txt`、示例输入与示例输出 |
| 可扩展性 | 支持 `OPENAI_BASE_URL` 与 `OPENAI_MODEL` 切换模型供应商 |

## 示例输出

`output/` 目录已提供 3 份示例纪要：

- `output/test_case_1_product_minutes.md`
- `output/test_case_2_marketing_minutes.md`
- `output/test_case_3_hr_minutes.md`

> 说明：仓库中的示例输出用于展示格式与抽取效果；实际运行结果会随模型版本与参数略有差异。
