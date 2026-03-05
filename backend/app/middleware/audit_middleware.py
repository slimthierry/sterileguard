import time
from typing import Callable

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from app.config.database import async_session_factory
from app.auth.audit import create_audit_log
from app.auth.security import decode_access_token


class AuditMiddleware(BaseHTTPMiddleware):
    EXCLUDED_PATHS = {"/docs", "/redoc", "/openapi.json", "/health"}

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        if request.url.path in self.EXCLUDED_PATHS:
            return await call_next(request)

        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time

        if request.method in ("GET",) and response.status_code < 400:
            return response

        user_id = None
        auth_header = request.headers.get("authorization")
        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
            payload = decode_access_token(token)
            if payload:
                user_id = int(payload.get("sub", 0)) or None

        client_ip = request.client.host if request.client else None

        try:
            async with async_session_factory() as session:
                await create_audit_log(
                    db=session,
                    user_id=user_id,
                    action=f"{request.method} {request.url.path}",
                    entity_type="http_request",
                    entity_id=None,
                    details={
                        "method": request.method,
                        "path": request.url.path,
                        "status_code": response.status_code,
                        "process_time_ms": round(process_time * 1000, 2),
                        "query_params": dict(request.query_params),
                    },
                    ip_address=client_ip,
                )
                await session.commit()
        except Exception:
            pass

        return response
