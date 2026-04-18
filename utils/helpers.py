import re


def sanitize_input(text):
    """Очистка ввода от недопустимых символов"""
    allowed = r'[^0-9\.\+\-\*\/\^\(\)a-zA-Z]'
    return re.sub(allowed, '', text.lower())


def format_number(num):
    """Форматирование числа для отображения"""
    if isinstance(num, float):
        if num.is_integer():
            return int(num)
        return round(num, 10)
    return num


def truncate_result(result_str, max_len=15):
    """Сокращение длинного результата"""
    if len(result_str) > max_len:
        try:
            num = float(result_str)
            return f"{num:.6e}"
        except:
            return result_str[:max_len] + "..."
    return result_str