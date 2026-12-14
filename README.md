# Task Manager MCP Server

A lightweight Model Context Protocol (MCP) server for managing tasks with SQLite persistence, built with **FastMCP**, **SQLite**, and **LangChain (Gemini)**.

## Features

- **SQLite Persistence** (`src/mcp_server/database.py`): Stores tasks (`task_id`, `title`, `description`, `priority`, `status`) in `data/tasks.db`.
- **MCP Server** (`src/mcp_server/server.py`, *in progress*): Exposes `create_task`, `list_tasks`, and `update_task_status` tools over HTTP (`http://127.0.0.1:8000/mcp`).
- **MCP & LangChain Clients** (*planned*): Direct `fastmcp.Client` test script and a Gemini-powered LangChain agent (`langchain-google-genai`).

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- A Google Gemini API key (for the LangChain client)

## Setup

1. Install dependencies from `MCP-server/`:
   ```powershell
   uv sync
   ```
2. Configure your environment variables in `.env` (use `.env.example` as a template):
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage

Initialize the SQLite database (`data/tasks.db`):
```powershell
uv run python -m mcp_server.database
```

Start the MCP server (once `server.py` is complete):
```powershell
uv run python -m mcp_server.server
```
