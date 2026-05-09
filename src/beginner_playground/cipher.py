"""String encryption helpers inspired by coursework exercises."""

_PRINTABLE_START = 32
_PRINTABLE_COUNT = 95


def _shift_printable(value: int, shift: int) -> str:
    normalized = (value - _PRINTABLE_START + shift) % _PRINTABLE_COUNT
    return chr(_PRINTABLE_START + normalized)


def caesar_cipher(text: str, key: int = 3, decrypt: bool = False) -> str:
    """Encrypt or decrypt printable ASCII text using a Caesar-style shift."""
    if key < 0 or key >= _PRINTABLE_COUNT:
        raise ValueError("key must be in range [0, 94]")

    if decrypt:
        key = -key
    return "".join(_shift_printable(ord(ch), key) for ch in text)


def extended_vigenere(text: str, key: str, decrypt: bool = False) -> str:
    """Encrypt or decrypt printable ASCII text with a repeating text key."""
    if not key:
        raise ValueError("key must not be empty")

    key_codes = [ord(ch) - _PRINTABLE_START for ch in key]
    result_chars: list[str] = []

    for index, char in enumerate(text):
        shift = key_codes[index % len(key_codes)]
        if decrypt:
            shift = -shift
        result_chars.append(_shift_printable(ord(char), shift))

    return "".join(result_chars)
