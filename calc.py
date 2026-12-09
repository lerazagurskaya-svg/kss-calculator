"""Консольный калькулятор (версия 2, оптимизированная)."""
import operator

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "**": operator.pow,
    "%": operator.mod,
}

def read_number(prompt):
    """Читает число; запятая допускается. Возвращает None, если введено q."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        if raw.lower() == "q":
            return None
        try:
            return float(raw)
        except ValueError:
            print("Ошибка: введите число.")

def read_operation():
    """Читает знак операции, пока не будет введён допустимый."""
    signs = " ".join(OPERATIONS)
    while True:
        op = input(f"Операция ({signs}): ").strip()
        if op in OPERATIONS:
            return op
        print("Ошибка: неизвестная операция.")

def calculate(a, op, b):
    """Выполняет операцию; при недопустимых данных вызывает ValueError."""
    if op in ("/", "%") and b == 0:
        raise ValueError("деление на ноль невозможно")
    try:
        result = OPERATIONS[op](a, b)
    except OverflowError:
        raise ValueError("слишком большой результат")
    if isinstance(result, complex):
        raise ValueError("результат не является действительным числом")
    return result

def format_number(x):
    """Выводит 5 вместо 5.0 и убирает погрешность вида 0.30000000000000004."""
    return str(int(x)) if x.is_integer() else str(round(x, 10))

def main():
    print("Калькулятор. Для выхода введите q вместо первого числа.")
    while True:
        a = read_number("Первое число: ")
        if a is None:
            print("Выход.")
            break
        op = read_operation()
        b = read_number("Второе число: ")
        if b is None:
            print("Выход.")
            break
        try:
            print("Результат:", format_number(calculate(a, op, b)))
        except ValueError as err:
            print("Ошибка:", err)

if __name__ == "__main__":
    main()

