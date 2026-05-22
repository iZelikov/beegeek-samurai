import string


def evaluate(func, *args):
    try:
        result = func(*args)
    except Exception:
        return 'Во время выполнения функции произошла ошибка'
    else:
        return result


class PasswordTooShortError(Exception):
    pass


class NotEnoughUppercaseError(Exception):
    pass


class NotEnoughLowercaseError(Exception):
    pass


class NotEnoughDigitsError(Exception):
    pass


def is_correct_password(password, /, *, length, upper, lower, numeric):
    if len(password) < length:
        raise PasswordTooShortError('Пароль короче допустимой длины')

    if sum(c in string.ascii_uppercase for c in password) < upper:
        raise NotEnoughUppercaseError('Пароль содержит недостаточно заглавных букв')

    if sum(c in string.ascii_lowercase for c in password) < lower:
        raise NotEnoughLowercaseError('Пароль содержит недостаточно строчных букв')

    if sum(c.isdigit() for c in password) < numeric:
        raise NotEnoughDigitsError('Пароль содержит недостаточно цифр')

    return True


class BookNotFoundError(Exception):
    pass


class BookNotAvailableError(Exception):
    pass

class BookNotBorrowedError(Exception):
    pass

class Library:
    def __init__(self):
        self.books = {}

    def _check(self, name, message):
        try:
            return self.books[name]
        except KeyError:
            raise BookNotFoundError(f"Книга '{name}' {message}")


    def add_book(self, name):
        self.books[name] = 1

    def borrow_book(self, name):
        if self._check(name, 'отсутствует в библиотеке'):
            self.books[name] = 0
        else:
            raise BookNotAvailableError(f"Книга '{name}' уже выдана")

    def return_book(self, name):
        book = self._check(name, 'не принадлежит библиотеке')
        if book == 0:
            self.books[name] = 1
        else:
            raise BookNotBorrowedError(f"Книга '{name}' не выдавалась")
