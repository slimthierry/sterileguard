from fastapi import HTTPException, status


class SterileGuardException(HTTPException):
    def __init__(self, detail: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        super().__init__(status_code=status_code, detail=detail)


class NotFoundException(SterileGuardException):
    def __init__(self, entity: str, entity_id: int | str):
        super().__init__(
            detail=f"{entity} avec l'identifiant '{entity_id}' non trouvé(e).",
            status_code=status.HTTP_404_NOT_FOUND,
        )


class DuplicateException(SterileGuardException):
    def __init__(self, entity: str, field: str, value: str):
        super().__init__(
            detail=f"{entity} avec {field} '{value}' existe déjà.",
            status_code=status.HTTP_409_CONFLICT,
        )


class ValidationException(SterileGuardException):
    def __init__(self, detail: str):
        super().__init__(
            detail=detail,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        )


class SterilizationException(SterileGuardException):
    def __init__(self, detail: str):
        super().__init__(
            detail=f"Erreur de stérilisation : {detail}",
            status_code=status.HTTP_400_BAD_REQUEST,
        )


class InfectionException(SterileGuardException):
    def __init__(self, detail: str):
        super().__init__(
            detail=f"Erreur d'infection : {detail}",
            status_code=status.HTTP_400_BAD_REQUEST,
        )
