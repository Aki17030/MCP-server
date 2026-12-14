from typing import Literal
from uuid import uuid4

from fastmcp import fastmcp

from mcp_server.database import(
    get_all_tasks,
    save_task,
    update_task_status_in_db,
    init_db
)

mcp= fastmcp("Task Manager MCP")