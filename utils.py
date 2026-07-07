def add(a, b):
    """Devuelve la suma de a y b."""
    return a + b


def subtract(a, b):
    """Devuelve la resta de a y b."""
    return a - b


def is_palindrome(text):
    """Devuelve True si el texto se lee igual al derecho y al reves."""
    normalized = text.lower().replace(" ", "")
    return normalized == normalized[::-1]


def reverse_string(text):
    """Devuelve el texto invertido."""
    return text[::-1]
