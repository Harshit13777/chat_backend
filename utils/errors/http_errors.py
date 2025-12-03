# core/errors/http_errors.py
from core.errors.base import APIError

# ---- Client errors (4xx) ----
class BadRequestError(APIError):
    def __init__(self, msg="Bad request", err=None):
        super().__init__(code="BAD_REQUEST", msg=msg, status=400, err=err)

class AuthenticationError(APIError):
    def __init__(self, msg="Authentication required", err=None):
        super().__init__(code="AUTH_REQUIRED", msg=msg, status=401, err=err)

class PermissionDeniedError(APIError):
    def __init__(self, msg="Permission denied", err=None):
        super().__init__(code="PERMISSION_DENIED", msg=msg, status=403, err=err)

class NotFoundError(APIError):
    def __init__(self, msg="Resource not found", err=None):
        super().__init__(code="NOT_FOUND", msg=msg, status=404, err=err)

class ConflictError(APIError):
    def __init__(self, msg="Conflict", err=None):
        super().__init__(code="CONFLICT", msg=msg, status=409, err=err)

# ---- Server errors (5xx) ----
class InternalServerError(APIError):
    def __init__(self, msg="Internal Server Error", err=None):
        super().__init__(code="SERVER_ERROR", msg=msg, status=500, err=err)

class ServiceUnavailableError(APIError):
    def __init__(self, msg="Service Unavailable", err=None):
        super().__init__(code="SERVICE_UNAVAILABLE", msg=msg, status=503, err=err)

# ---- Redirect (3xx) example (rare in APIs) ----
class RedirectError(APIError):
    def __init__(self, msg="Redirect", status=302, err=None):
        super().__init__(code="REDIRECT", msg=msg, status=status, err=err)
