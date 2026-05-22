import time

def linear_search(arr, target):
    steps = []
    for i in range(len(arr)):
        steps.append(i)
        if arr[i] == target:
            return i, steps
    return -1, steps

def binary_search(arr, target):
    steps = []
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        steps.append(mid)
        
        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    return -1, steps

def main():
    print("=" * 50)
    print(" ПРОГРАММА: ПОИСК ЭЛЕМЕНТА В МАССИВЕ ")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("Введите числа через пробел: ")
            source_array = [int(x) for x in user_input.split()]
            if not source_array:
                print("Массив не должен быть пустым!")
                continue
            break
        except ValueError:
            print("Ошибка: вводите только целые числа!")

    while True:
        try:
            target = int(input("Введите число для поиска: "))
            break
        except ValueError:
            print("Ошибка: введите целое число!")

    print("\n--- РЕЗУЛЬТАТЫ ПОИСКА ---")
    
    start_time = time.perf_counter()
    lin_index, lin_steps = linear_search(source_array, target)
    lin_time = (time.perf_counter() - start_time) * 1000
    
    print(f"\n[Линейный поиск]:")
    if lin_index != -1:
        print(f"  -> Индекс элемента: {lin_index}")
    else:
        print("  -> Элемент не найден.")
    print(f"  -> Проверенные индексы: {lin_steps}")
    print(f"  -> Время: {lin_time:.4f} мс")

    sorted_array = sorted(source_array)
    print(f"\n[Бинарный поиск] (Массив отсортирован: {sorted_array}):")
    
    start_time = time.perf_counter()
    bin_index, bin_steps = binary_search(sorted_array, target)
    bin_time = (time.perf_counter() - start_time) * 1000
    
    if bin_index != -1:
        print(f"  -> Индекс в отсортированном массиве: {bin_index}")
    else:
        print("  -> Элемент не найден.")
    print(f"  -> Рассмотренные индексы (mid): {bin_steps}")
    print(f"  -> Время: {bin_time:.4f} мс")
    print("=" * 50)

if __name__ == "__main__":
    main()