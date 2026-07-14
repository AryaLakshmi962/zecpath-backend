"""
Shared, framework-level helpers that any app can reuse.
Keeping this separate from views.py enforces separation of concerns:
views handle HTTP, utils hold small reusable helpers with no request/response
coupling of their own.
"""

from rest_framework.response import Response


def api_response(data=None, message="", status_code=200, success=True):
    """
    Standard envelope for API responses across the project, so every
    endpoint returns a consistent shape instead of ad-hoc dicts.
    """
    return Response(
        {
            "success": success,
            "message": message,
            "data": data,
        },
        status=status_code,
    )
