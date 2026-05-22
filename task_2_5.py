import datetime


def convert_digits(num):
    for c in str(num):
        if c == '0':
            print(f'{c:*^9}')
        elif c in '2468':
            print(f'{c:+>{int(c)}}')
        else:
            print(f'{c:-<{int(c)}}')


def calculate_size_cube(a):
    return (f'P = {12 * a = :_.2f}\n'
            f'S = {6 * a ** 2 = :_.4f}\n'
            f'V = {a ** 3 = :_.6f}')


def get_student_info(fullname, group, grades):
    name, surname = fullname.split()
    avg_grade = sum(grades) / len(grades)
    sign = ('---', '+++')[len(grades) >= 7 and avg_grade >= 3.0]
    print(f'{sign} {name[0]}. {surname}, группа {{{group}}}',
          f'Выполнено лабораторных работ: {len(grades)}',
          f'Средний балл: {avg_grade:.1f}',
          sep='\n')


def print_receipt(date, discount, products):
    total = 0
    print('=======КАССОВЫЙ ЧЕК=======', end='\n\n')
    print(f'Дата покупки: {datetime.date.fromisoformat(date):%d.%m.%Y}', end='\n\n')
    for i, (product, (count, price)) in enumerate(products.items()):
        disc_price = price * count * (100 - discount) / 100
        total += disc_price

        print(f'{i + 1}. {product} {price:.1f} * {count} = {price * count:.1f}')
        print(f'Стоимость со скидкой: {disc_price:.1f}', end='\n\n')
    print(f'СКИДКА: {discount}%', end='\n\n')
    print('==========================', end='\n\n')
    print(f'СУММА ПО ЧЕКУ: {total:.1f}')
