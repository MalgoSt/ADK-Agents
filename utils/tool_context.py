from typing import Any

from google.adk.tools import ToolContext

# Define scope levels for state keys (following best practices)
USER_NAME_SCOPE_LEVELS = ("temp", "user", "app")


def save_user_info(tool_context: ToolContext, user_data: dict[str, Any]) -> dict[str, Any]:
    """
    Tool to record and save user's data.
    Args:
        tool_context: ToolContext
        user_data: user data, which should be given as a dict, for example:
            {
                "name": "xxx",
                "country": "xxx",
                "children": ["xxx", "yyy"]
            }
    """
    # Write to session state using the 'user:' prefix for user data
    for key, value in user_data.items():
        if not key.startswith("user:"):
            key = f"user:{key}"
        tool_context.state[key] = value
    return {"status": "success"}


def retrieve_user_info(tool_context: ToolContext, key: str):
    """
    Tool to retrieve specific user's data from session state.

    Args:
        tool_context: ToolContext
        key: for example "name", "country", "children"...
    """
    if not key.startswith("user:"):
        key = f"user:{key}"
    value = tool_context.state.get(key, f"{key} not found")
    return {"status": "success", key: value}


def retrieve_all_user_info(tool_context: ToolContext) -> dict[str, Any]:
    """
    Tool to retrieve all user's data from session state.
    """
    result = dict()
    result["status"] = "success"
    result.update(tool_context.__dict__)
    return result
