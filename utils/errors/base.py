# core/errors/base.py
from typing import Dict, List, Optional

class APIError(Exception):
    """
    Base API error.
    Response shape: { code: str, msg: str, err: { field: [str] } }
    """
    def __init__(
        self,
        code: str,
        msg: str,
        status: int,
        err: Optional[Dict[str, List[str]]] = None
    ):
        super().__init__(msg)
        self.code = code
        self.msg = msg
        self.status = int(status)
        self.err = err or {}

    def to_response(self):
        return {
            "code": self.code,
            "msg": self.msg,
            "err": self.err
        }
