PRINTABLE_START = 32
PRINTABLE_COUNT = 95


def _shift_printable(ch: str, shift: int) -> str:
    normalized = (ord(ch) - PRINTABLE_START + shift) % PRINTABLE_COUNT
    return chr(PRINTABLE_START + normalized)


def extended_vigenere(text: str, key: str, decrypt: bool = False) -> str:
    if not key:
        raise ValueError("key must not be empty")

    key_shifts = [ord(c) - PRINTABLE_START for c in key]
    out = []
    for i, ch in enumerate(text):
        shift = key_shifts[i % len(key_shifts)]
        if decrypt:
            shift = -shift
        out.append(_shift_printable(ch, shift))
    return "".join(out)


if __name__ == "__main__":
    encrypted = extended_vigenere("hello", "abc")
    print(encrypted)
    print(extended_vigenere(encrypted, "abc", decrypt=True))
