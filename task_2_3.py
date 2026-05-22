import string


def rhombus(h, fill_value: str = '!'):
    for i in range(h):
        print(('*' * (2 * (h // 2 - abs(i - h // 2)) + 1)).center(h, fill_value))


def normalize_bits(binary):
    max_length = len(max(binary, key=len))
    return [b_str.zfill(max_length) for b_str in binary]


def relate_and_translate(alphabet: str, text: str) -> str:
    table = str.maketrans(string.ascii_lowercase, alphabet)
    return text.lower().translate(table)


def encode(text: str, step: int) -> str:
    new_lower = string.ascii_lowercase[-step:] + string.ascii_lowercase[:-step]
    new_upper = string.ascii_uppercase[-step:] + string.ascii_uppercase[:-step]
    table = str.maketrans(new_lower + new_upper, string.ascii_letters)
    return text.translate(table)


def decode(text: str, step: int) -> str:
    return encode(text, -step)
