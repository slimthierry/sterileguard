from enum import Enum
from functools import wraps
from typing import Callable

from fastapi import HTTPException, status


class Role(str, Enum):
    ADMIN = "admin"
    MEDECIN_HYGIENISTE = "medecin_hygieniste"
    INFIRMIER_HYGIENISTE = "infirmier_hygieniste"
    TECHNICIEN_STERILISATION = "technicien_sterilisation"
    CADRE_BLOC = "cadre_bloc"
    PHARMACIEN = "pharmacien"


ROLE_PERMISSIONS: dict[Role, list[str]] = {
    Role.ADMIN: ["*"],
    Role.MEDECIN_HYGIENISTE: [
        "infections:read", "infections:write", "infections:delete",
        "surveillance:read", "surveillance:write",
        "instruments:read",
        "sterilization:read",
        "departments:read",
        "dashboard:read",
        "audit:read",
        "users:read",
    ],
    Role.INFIRMIER_HYGIENISTE: [
        "infections:read", "infections:write",
        "surveillance:read",
        "instruments:read",
        "sterilization:read",
        "departments:read",
        "dashboard:read",
    ],
    Role.TECHNICIEN_STERILISATION: [
        "sterilization:read", "sterilization:write", "sterilization:validate",
        "instruments:read", "instruments:write",
        "departments:read",
        "dashboard:read",
    ],
    Role.CADRE_BLOC: [
        "instruments:read", "instruments:write",
        "sterilization:read",
        "departments:read", "departments:write",
        "dashboard:read",
        "infections:read",
        "surveillance:read",
    ],
    Role.PHARMACIEN: [
        "instruments:read",
        "sterilization:read", "sterilization:validate",
        "departments:read",
        "dashboard:read",
        "audit:read",
    ],
}


def has_permission(role: Role, permission: str) -> bool:
    permissions = ROLE_PERMISSIONS.get(role, [])
    if "*" in permissions:
        return True
    return permission in permissions


def require_permission(permission: str) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs):
            current_user = kwargs.get("current_user")
            if current_user is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Authentification requise",
                )
            user_role = Role(current_user.role)
            if not has_permission(user_role, permission):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Permission insuffisante. Rôle '{user_role.value}' ne dispose pas de la permission '{permission}'.",
                )
            return await func(*args, **kwargs)
        return wrapper
    return decorator


def require_roles(*roles: Role) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs):
            current_user = kwargs.get("current_user")
            if current_user is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Authentification requise",
                )
            user_role = Role(current_user.role)
            if user_role not in roles and user_role != Role.ADMIN:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Accès réservé aux rôles : {', '.join(r.value for r in roles)}",
                )
            return await func(*args, **kwargs)
        return wrapper
    return decorator
