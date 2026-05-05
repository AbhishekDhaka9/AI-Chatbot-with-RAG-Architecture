# AI Chatbot with RAG Architecture

## Overview
This project is an experimental AI chatbot built using CrewAI and RAG-style tooling. It uses YouTube channel search tools to research video content, then generates blog-style output based on the video topic.

The architecture includes:
- `main.py` — entry point that configures and executes the CrewAI workflow
- `agents.py` — defines the researcher and writer agents
- `tasks.py` — defines the research and writer tasks
- `tools.py` — configures the YouTube search tool used by the agents
- `.env` — stores secrets and API configuration
- `requirements.txt` — dependency list for the project

---

## Features
- Uses CrewAI agents and tasks
- Integrates with `crewai_tools` YouTube channel search
- Supports OpenRouter API as an OpenAI-compatible backend
- Writes research output and blog content to files

---

## Prerequisites
- Python 3.10 to 3.13
- A Python virtual environment is strongly recommended
- An OpenRouter API key

---

## Installation
1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create or update `.env` with your OpenRouter key.

```

### Notes
- `OPENROUTER_API_KEY` is mapped to `OPENAI_API_KEY` in `agents.py` for compatibility.
- The project also sets `OPENAI_BASE_URL` to `https://openrouter.ai/api/v1`.
- The default model configured is `meta-llama/llama-3.2-3b-instruct:free`.

---

## Project Configuration
### `tools.py`
- Initializes `YoutubeChannelSearchTool`
- Configure either a handle or a full YouTube channel URL
- Example:
  ```python
  yt_tool = YoutubeChannelSearchTool(
      youtube_channel_handle='@daveebbelaar'
  )
  ```

### `agents.py`
- Defines two CrewAI agents:
  - `blog_researcher_agent` for researching YouTube topic content
  - `blog_writer_agent` for writing blog-style output
- Both agents currently share the same YouTube tool.

### `tasks.py`
- Defines:
  - `research_task` to generate research content in `New-researched-data.md`
  - `writer_task` to generate blog content in `New-blog-post.md`

---

## Usage
Run the main script:
```bash
python main.py
```

The pipeline will perform research and then generate blog-style output.

---

## Output Files
- `New-researched-data.md` — research summary output
- `New-blog-post.md` — blog content output

---

## Troubleshooting
### `OPENAI_API_KEY` not set
Ensure `.env` exists and contains `OPENROUTER_API_KEY`. Restart the terminal or re-activate the virtual environment after editing `.env`.

### Invalid YouTube channel URL
The tool may require a valid YouTube channel URL. If you see an invalid URL error, update `tools.py` to use:
```python
yt_tool.add('https://www.youtube.com/@channelname')
```

### Dependency issues
If packages fail to install, run:
```bash
pip install --upgrade pip
pip install -r requirement.txt
```

---

## Notes
This README is intentionally concise and focused on getting the project running quickly. Adjust model settings, channel configuration, and task output targets as needed for your use case.