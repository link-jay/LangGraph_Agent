# LangGraph_Agent

# 准备工作
## 依赖
- Python
- dotenv
- langgraph
- langchain-openai
- [Windows可以使用pyreadline3替代readline，或者直接把它注释掉]

``` base
$ python -m venv venv
$ venv/bin/pip install dotenv langgraph langchain-openai
```
``` powershell
$ python -m venv venv
$ venv/scripts/pip install dotenv langgraph langchain-openai

```

## 环境变量文件
准备一个 `.env` 文件，并填入以下内容 —— `DEEPSEEK_API_KEY=...`、`DEEPSEEK_BASE_URL=https://api.deepseek.com`、`DEEPSEEK_MODEL=...`

## 快速开始
```
python launch.py -q 你能做什么
```
