import random
import string

def generate_code(length: int = 6) -> str:
    """Generate a random alphanumeric code."""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))