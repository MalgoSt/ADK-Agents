import inspect
from datetime import datetime
from functools import wraps
from typing import Callable, Any


def tool_result(func: Callable):
    """
    Decorator that wraps function results into a standardized dict with 'status': 'success' or 'error',
    and 'result' or 'error_message'.
    It preserves name, docstrings, parameters and typehints of original function.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            output = {"status": "success"}
            if result:
                output["result"] = result
        except BaseException as ex:
            output = {
                "status": "error",
                "error_message": f"{type(ex).__name__}: {str(ex)}"
            }
        return output

    # Preserve full function signature (parameters + type hints)
    wrapper.__signature__ = inspect.signature(func)

    return wrapper


@tool_result
def get_current_datetime():
    """
    Current datetime in the format %Y-%m-%d %H:%M %A.

    Returns:
        Success: {"status": "success", "result": "YYYY-MM-DD HH:MM DayOfWeek"}
        Error: {"status": "error", "error_message": "..."}
    """
    # @tool_result wrapper adds status
    return datetime.now().strftime("%Y-%m-%d %H:%M %A")
