from random import choice, shuffle
import string


def convert_temperature(temp, /, *, scale):
    s = {'C': 'F', 'F': 'C'}
    t = (5 * (temp - 32) / 9, 9 * temp / 5 + 32)[scale == "C"]
    return f'{t:.2f} °{s[scale]}'


def generate_password(length, /, *, upper, lower, numeric):
    pwd = [choice(string.ascii_uppercase) for _ in range(upper)]
    pwd += [choice(string.ascii_lowercase) for _ in range(lower)]
    pwd += [choice(string.digits) for _ in range(numeric)]
    pwd += [choice(string.ascii_letters) for _ in range(length - len(pwd))]
    shuffle(pwd)
    return ''.join(pwd)


def remove_marks(text, /, *, marks):
    remove_marks.__dict__['count'] = remove_marks.__dict__.get('count', 0) + 1
    m_set = set(marks)
    return ''.join(c for c in text if c not in m_set)
