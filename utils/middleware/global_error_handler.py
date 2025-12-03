# core/middleware/global_error_handler.py
import logging
import traceback
from django.http import JsonResponse
from django.core.exceptions import ValidationError
from core.errors import APIError
from core.errors import (
    BadRequestError,
)
# logger
logger = logging.getLogger(__name__)

class GlobalErrorHandlerMiddleware:
    """
    Catch exceptions, convert to structured JSON {code,msg,err}, return proper HTTP status.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            return self.get_response(request)
        except Exception as exc:
            # If it's already our APIError (or subclass), use directly
            if isinstance(exc, APIError):
                api_err = exc
            # Convert Django ValidationError -> BadRequestError preserving messages
            elif isinstance(exc, ValidationError):
                # ValidationError.message_dict exists for field errors
                if hasattr(exc, "message_dict"):
                    err = {k: [str(m) for m in v] for k, v in exc.message_dict.items()}
                else:
                    err = {"__all__": [str(m) for m in exc.messages]}
                api_err = BadRequestError(msg="Validation failed", err=err)
            else:
                # For unexpected exceptions, log and wrap into 500
                logger.error("Unhandled exception: %s", exc, exc_info=True)
                api_err = APIError(code="SERVER_ERROR", msg="Internal Server Error", status=500, err={})

            response_data = api_err.to_response()

            # Optional: include debug trace when DEBUG True or custom header set
            include_debug = False
            try:
                from django.conf import settings
                include_debug = bool(getattr(settings, "DEBUG", False))
            except Exception:
                include_debug = False

            if include_debug:
                response_data["debug"] = traceback.format_exc()

            return JsonResponse(response_data, status=api_err.status)
