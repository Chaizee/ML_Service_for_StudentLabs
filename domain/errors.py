class MLServiceError(Exception):
    pass

class ModelResponseError(RuntimeError):
    pass

class InputTooLongError(ValueError):
    pass

class ProviderNotReadyError(MLServiceError):
    pass