"""Domain exception hierarchy."""


class AppError(Exception):
    """Base application error."""


class NotFoundError(AppError):
    """Resource not found."""


class ConflictError(AppError):
    """Duplicate / conflict."""


class UnauthorizedError(AppError):
    """Auth failure."""


class ForbiddenError(AppError):
    """Access denied."""


class ValidationError(AppError):
    """Domain validation failure."""
