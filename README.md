# Prompt 实验室

一个用于练习 Prompt Engineering 和模型参数对比的命令行小项目。项目支持输入 system prompt、user prompt 和模型参数，调用大模型后保存实验记录，并提供历史查看、实验对比和结论记录功能。

## 功能

- 输入 system prompt 和 user prompt
- 调整 temperature、top_p、max_output_tokens
- 调用 OpenAI-compatible LLM API
- 将每次实验保存为 JSONL 记录
- 查看历史实验摘要
- 输入两个实验编号，对比 prompt、参数和回答
- 将人工观察结论追加写入 Markdown 笔记

## 技术栈

- Python
- OpenAI API
- python-dotenv
- JSON / JSONL
- Markdown

## 文件说明

```text
prompt_lab.py            # 运行一次 prompt 实验
view_experiments.py      # 查看历史实验摘要
compare_experiments.py   # 对比两次实验
record_conclusion.py     # 记录实验观察结论
experiments.jsonl        # 本地实验记录，默认不上传
conclusions.md           # 本地结论笔记，默认不上传
```

## 运行方式

```bash
pip install -r requirements.txt
copy .env.example .env
python prompt_lab.py
```

然后把 `.env` 中的 `OPENAI_API_KEY` 改成自己的 API Key。

查看历史实验：

```bash
python view_experiments.py
```

对比两次实验：

```bash
python compare_experiments.py
```

记录实验结论：

```bash
python record_conclusion.py
```

## 学习重点

- system prompt 负责设定角色、规则和输出要求。
- user prompt 负责表达用户本次真实问题或任务。
- temperature 越低，回答通常越稳定；越高，回答通常越发散。
- top_p 控制模型候选词选择范围。
- max_output_tokens 控制模型最多输出长度。
- JSONL 适合保存“一行一条”的实验记录。
- `json.dumps()` 用于字典转 JSON 字符串，`json.loads()` 用于 JSON 字符串转字典。

## 项目亮点

- 不只调用模型，还保存实验记录，方便对比 prompt 和参数效果。
- 支持将实验观察写成 Markdown 结论，便于项目复盘和面试表达。
- 使用 `.env` 管理 API Key，避免密钥硬编码。
