from pathlib import Path


def check_key(key):
    return isinstance(key, int) and 0 <= key <= 94


def check_upper_lower(text):
    upper = sum(ch.isupper() for ch in text)
    lower = sum(ch.islower() for ch in text)
    return [upper, lower]


def encrypt_decrypt_string(text, key=3, option=1):
    if option not in (1, 2):
        return "Invalid option!"
    if not check_key(key):
        return "Invalid key!"

    if option == 2:
        key = -key

    out = []
    for ch in text:
        val = (ord(ch) - 32 + key) % 95 + 32
        out.append(chr(val))
    return "".join(out)


def count_words_in_file(path):
    p = Path(path)
    if not p.exists():
        return "Wrong file or file path"

    words = []
    with p.open("r", encoding="utf-8") as f:
        for line in f:
            for word in line.split():
                words.append(word.rstrip("\n.,?!").upper())

    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def summarise_data(path, col_index):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(path)

    vals = []
    with p.open("r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) <= col_index:
                continue
            try:
                vals.append(float(parts[col_index]))
            except ValueError:
                continue

    total = sum(vals)
    return [max(vals), min(vals), total, len(vals), round(total / len(vals), 2)]
