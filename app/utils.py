from secrets import choice

def generate_otp(digits: int = 6) -> str:
    """Generate a numeric OTP of specified length."""
    return "".join(choice("0123456789") for _ in range(digits))
