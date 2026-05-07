arr = [42, 15, -7, 88, 33, 25, 20, 14, 9, 2, 0, -5, 77, 11, 56, 3]

print(f"Масив \033[34m{len(arr)}\033[0m елементів:")
print("\033[31m" + " ".join(map(str, arr)) + "\033[0m")

try:
    user_input = input("Введіть \033[34m2\033[0m номера елементів масиву: \033[31m")
    print("\033[0m", end="")
    
    idx1, idx2 = map(int, user_input.split())

    start_idx = min(idx1, idx2)
    end_idx = max(idx1, idx2)

    sub_arr = arr[start_idx:end_idx + 1]

    print(f"Масив \033[34m{len(sub_arr)}\033[0m елементів:")
    print("\033[31m" + " ".join(map(str, sub_arr)) + "\033[0m")

    is_descending = True
    for i in range(len(sub_arr) - 1):
        if sub_arr[i] < sub_arr[i+1]:
            is_descending = False
            break
    if is_descending:
        print("впорядковано по спаданню")
    else:
        print("НЕ впорядковано по спаданню")

except ValueError:
    print("Помилка: введіть два цілих числа через пробіл.")
except IndexError:
    print("Помилка: індекси виходять за межі масиву.")