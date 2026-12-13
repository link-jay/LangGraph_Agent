# LangGraph_Agent

# 准备工作
## 依赖
- Python
- dotenv
- langgraph
- langchain-openai
- langgraph-checkpoint-sqlite(给持久化使用)
- [Windows可以使用pyreadline3替代readline，或者直接把它注释掉]

``` bash
$ python -m venv venv
$ venv/bin/pip install dotenv langgraph langchain-openai
```
``` powershell
$ python -m venv venv
$ venv/scripts/pip install dotenv langgraph langchain-openai pyreadline3

```
(`venv`的名称是硬编码，需要自定义可以修改`launch.py`，也可以选择绕过`launch.py`直接启动`agese.py/agent.py`)


## 环境变量文件
准备一个 `.env` 文件，并填入以下内容 —— `DEEPSEEK_API_KEY=...`、`DEEPSEEK_BASE_URL=https://api.deepseek.com`、`DEEPSEEK_MODEL=...`

# 快速开始
```
python launch.py -q 你能做什么
```

# 持久化会话
`agese`会从当前目录开始向上查找`.session.db`文件，如果不存在则默认使用仓库目录下的`.session.db`文件。
