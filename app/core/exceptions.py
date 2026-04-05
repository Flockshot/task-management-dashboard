

class AppException(Exception):
    def __init__(self, message: str, status_code: int, error_code: str):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)

class UserNotFoundException(AppException):
    def __init__(self):
        super().__init__("User not found.", 404, "USER_NOT_FOUND")

class UsernameAlreadyExistsException(AppException):
    def __init__(self):
        super().__init__("Username already registered.", 400, "USERNAME_EXISTS")

class InvalidCredentialsException(AppException):
    def __init__(self):
        super().__init__("Incorrect username or password.", 401, "INVALID_CREDENTIALS")

class InvalidTokenException(AppException):
    def __init__(self):
        super().__init__("Could not validate credentials.", 401, "INVALID_TOKEN")
        self.headers = {"WWW-Authenticate": "Bearer"}

class InvalidOTPException(AppException):
    def __init__(self):
        super().__init__("Invalid OTP.", 400, "INVALID_OTP")

class ExpiredOTPException(AppException):
    def __init__(self):
        super().__init__("OTP has expired.", 400, "EXPIRED_OTP")

class IncorrectPasswordException(AppException):
    def __init__(self):
        super().__init__("Incorrect old password.", 400, "INCORRECT_PASSWORD")

class ProjectNotFoundException(AppException):
    def __init__(self):
        super().__init__("Project not found.", 404, "PROJECT_NOT_FOUND")

class TaskNotFoundException(AppException):
    def __init__(self):
        super().__init__("Task not found.", 404, "TASK_NOT_FOUND")
