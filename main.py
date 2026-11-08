import random


def print_array(arr):
    for row in arr:
        print(row)


# --- ЗАГЛУШКИ ФУНКЦИЙ (будем заполнять их в отдельных ветках) ---
def func_6(arr):
    print("Суммы строк:")
    for i, row in enumerate(arr):
        print(f"Строка {i + 1}: {sum(row)}")

    print("Суммы столбцов:")
    cols = len(arr[0])
    for j in range(cols):
        col_sum = sum(arr[i][j] for i in range(len(arr)))
        print(f"Столбец {j + 1}: {col_sum}")


def func_16(arr):
    result = []
    for i, row in enumerate(arr):
        if 10 in row:
            result.append(i + 1)

    if result:
        print(f"Номера строк с элементом 10: {result}")
    else:
        print("Строк с элементом 10 нет.")


def func_21(arr):
    cols = len(arr[0])
    sums = []

    # Считаем сумму каждого столбца
    for j in range(cols):
        col_sum = sum(arr[i][j] for i in range(len(arr)))
        sums.append(col_sum)

    max_sum = max(sums)
    # Находим индексы столбцов с максимальной суммой (прибавляем 1 для красоты)
    best_cols = [j + 1 for j, s in enumerate(sums) if s == max_sum]

    print("Суммы всех столбцов:", sums)
    print(f"Максимальная сумма: {max_sum}")
    print(f"Столбец(ы) с максимальной суммой (нумерация с 1): {best_cols}")


def func_23(arr):
    # Находим минимальный размер, если массив не квадратный
    n = min(len(arr), len(arr[0]))
    diagonal = [arr[i][i] for i in range(n)]

    print("Элементы главной диагонали:", diagonal)
    print("Сумма элементов главной диагонали:", sum(diagonal))


def func_29(arr):
    # Считаем сумму элементов первой строки (индекс 0)
    first_row_sum = sum(arr[0])
    print(f"Сумма элементов первой строки: {first_row_sum}")

    # Проходим по всем элементам и заменяем те, что меньше суммы
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if arr[i][j] < first_row_sum:
                arr[i][j] = first_row_sum

    print("Массив после замены:")
    print_array(arr)


# -------------------------------------------------------------

def main():
    arr = None
    rows = None
    cols = None

    while True:
        print("\nГлавное меню:")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            rows = int(input("Введите количество строк: "))
            cols = int(input("Введите количество столбцов: "))
            arr = None  # сбрасываем старый массив при смене размера
            print(f"Размер задан: {rows}x{cols}")

        elif choice == "2":
            if not rows or not cols:
                print("Сначала введите размер массива (пункт 1).")
                continue
            print("1. Вручную\n2. Автоматически")
            sub = input("Выберите способ: ")
            if sub == "1":
                arr = []
                for i in range(rows):
                    row = []
                    for j in range(cols):
                        row.append(int(input(f"[{i}][{j}]: ")))
                    arr.append(row)
            elif sub == "2":
                arr = [[random.randint(0, 100) for _ in range(cols)] for _ in range(rows)]
            print("Массив создан.")

        elif choice == "3":
            if arr is None:
                print("Массив пуст.")
            else:
                print_array(arr)

        elif choice == "4":
            if arr is None:
                print("Сначала создайте массив (пункт 2).")
                continue

            while True:
                print("\n1. Функция 6\n2. Функция 16\n3. Функция 21\n4. Функция 23\n5. Функция 29\n6. Назад")
                f = input("Выберите функцию: ")
                if f == "1":
                    func_6(arr)
                elif f == "2":
                    func_16(arr)
                elif f == "3":
                    func_21(arr)
                elif f == "4":
                    func_23(arr)
                elif f == "5":
                    func_29(arr)
                elif f == "6":
                    break

        elif choice == "5":
            print("Выход...")
            break


if __name__ == "__main__":
    main()