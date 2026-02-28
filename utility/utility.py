from typing import Any, Optional, List
from datetime import datetime, timezone


def api_response(
    data: List[Any] = [None],
    message: str = "SUCCESS",
    success: bool = True,
    error: str | None = None,
) -> dict:

    return {
        "success": success,
        "message": message,
        "data": data,
        "error": error,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
