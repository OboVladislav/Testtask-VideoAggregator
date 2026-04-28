class AppError(Exception):
    pass


class EmptyDataError(AppError):
    pass


class UnknownFileExtension(AppError):
    pass


class UnknownReportError(AppError):
    pass
