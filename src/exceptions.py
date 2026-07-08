class VeridexException(Exception):
    pass

class InvalidWalletError(VeridexException):
    pass

class DetectionError(VeridexException):
    pass

class SorobanError(VeridexException):
    pass
