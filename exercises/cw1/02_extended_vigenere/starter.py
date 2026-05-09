PRINTABLE_START = 32
PRINTABLE_COUNT = 95


def extended_vigenere(text: str, key: str, decrypt: bool = False) -> str:
    # TODO: implement repeating key shift in printable range
    raise NotImplementedError


if __name__ == "__main__":
    encrypted = extended_vigenere("hello", "abc")
    print(encrypted)
    print(extended_vigenere(encrypted, "abc", decrypt=True))
