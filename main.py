from pathlib import Path
import sys

from files_lab import read_matrix
from table import row_sums, column_sums


def read_positive_integer(prompt: str = "Введите целое число больше нуля: ") -> int:
    """Повторяет ввод, пока не получено целое число > 0.

    Различает сообщения для нецелого ввода и для неположительного числа.
    """
    while True:
        raw = input(prompt)
        try:
            value = int(raw.strip())
        except ValueError:
            print("Ошибка: это не целое число. Попробуйте снова.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue
        return value


def main() -> int:
    matrix_path = Path("matrix.txt")
    report_path = Path("report.txt")

    # 1) Чтение и проверка входного файла. При любой ошибке report.txt не трогаем.
    try:
        matrix = read_matrix(matrix_path)
    except FileNotFoundError:
        print(f"Ошибка: файл {matrix_path} не найден.")
        return 1
    except UnicodeDecodeError as exc:
        print(f"Ошибка кодировки при чтении {matrix_path}: {exc}")
        return 1
    except PermissionError as exc:
        print(f"Ошибка доступа к файлу {matrix_path}: {exc}")
        return 1
    except OSError as exc:
        print(f"Ошибка ввода-вывода при чтении {matrix_path}: {exc}")
        return 1
    except ValueError as exc:
        print(f"Ошибка формата {matrix_path}: {exc}")
        return 1

    # 2) Проверка таблицы и вычисления до записи.
    try:
        rs = row_sums(matrix)
        cs = column_sums(matrix)
    except (TypeError, ValueError) as exc:
        print(f"Ошибка проверки данных: {exc}")
        return 1

    # 3) Формируем отчёт в памяти и только затем записываем.
    lines = [
        "Суммы строк: " + " ".join(str(x) for x in rs),
        "Суммы столбцов: " + " ".join(str(x) for x in cs),
    ]
    content = "\n".join(lines) + "\n"

    try:
        report_path.write_text(content, encoding="utf-8")
    except PermissionError as exc:
        print(f"Ошибка доступа при записи {report_path}: {exc}")
        return 1
    except OSError as exc:
        print(f"Ошибка ввода-вывода при записи {report_path}: {exc}")
        return 1

    print(f"Отчёт записан в {report_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())