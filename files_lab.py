from pathlib import Path
from typing import List


def read_matrix(path: Path | str) -> List[List[int]]:
    """Читает матрицу из текстового файла в UTF-8.

    Формат:
        первая строка: <rows> <cols>   (положительные целые)
        далее ровно rows строк по ровно cols целых чисел.

    Допускается один завершающий перевод строки после последней строки данных.
    Лишние (пустые или непустые) строки — ошибка.
    При нарушении формата выбрасывает ValueError с указанием номера строки.
    """
    path = Path(path)

    # Читаем байты и декодируем строго в UTF-8 — UnicodeDecodeError пробрасываем.
    text = path.read_bytes().decode("utf-8")

    if text == "":
        raise ValueError("файл пуст: ожидался заголовок 'rows cols'")

    # Нормализуем переводы строк.
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Отделяем возможный единственный завершающий перевод строки.
    ends_with_newline = text.endswith("\n")
    if ends_with_newline:
        text = text[:-1]

    # После удаления одного завершающего перевода в конце не должно быть пустых строк.
    lines = text.split("\n")

    if len(lines) == 0 or lines[0] == "":
        raise ValueError("строка 1: пустой заголовок, ожидалось 'rows cols'")

    header_parts = lines[0].split()
    if len(header_parts) != 2:
        raise ValueError(
            f"строка 1: заголовок должен содержать ровно два числа, получено {len(header_parts)}"
        )
    try:
        rows = int(header_parts[0])
        cols = int(header_parts[1])
    except ValueError:
        raise ValueError(
            f"строка 1: размеры должны быть целыми числами: {lines[0]!r}"
        )
    if rows <= 0 or cols <= 0:
        raise ValueError(
            f"строка 1: количество строк и столбцов должно быть больше нуля, получено {rows} x {cols}"
        )

    data_lines = lines[1:]
    if len(data_lines) < rows:
        raise ValueError(
            f"строк данных {len(data_lines)}, ожидалось {rows}"
        )
    if len(data_lines) > rows:
        # Указываем номер первой лишней строки в файле (1-based, с учётом заголовка).
        extra_index = 1 + rows + 1  # заголовок + rows строк + 1 = первая лишняя
        raise ValueError(
            f"строка {extra_index}: лишние данные, ожидалось ровно {rows} строк"
        )

    matrix: List[List[int]] = []
    for r, line in enumerate(data_lines, start=1):
        file_line_no = r + 1  # 1-based номер в файле с учётом заголовка
        if line == "":
            raise ValueError(f"строка {file_line_no}: пустая строка, ожидалось {cols} целых чисел")
        parts = line.split()
        if len(parts) != cols:
            raise ValueError(
                f"строка {file_line_no}: ожидалось {cols} чисел, получено {len(parts)}"
            )
        row: List[int] = []
        for c, token in enumerate(parts, start=1):
            try:
                row.append(int(token))
            except ValueError:
                raise ValueError(
                    f"строка {file_line_no}, столбец {c}: не целое число: {token!r}"
                )
        matrix.append(row)

    return matrix