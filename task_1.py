def max_min_value(arr: list) -> tuple:

    if not arr:
        raise ValueError("Список не може бути порожнім")

    if len(arr) == 1:
        return arr[0], arr[0]
    
    left_arr = arr[:len(arr) // 2]
    right_arr = arr[len(arr) // 2:]

    left_min, left_max = max_min_value(left_arr)
    right_min, right_max = max_min_value(right_arr)
    return (min(left_min, right_min), max(left_max, right_max))


if __name__ == "__main__":

    arr = [1, 5, 2, 8, 6, 0, 7, 3, 4, 9, 15, 22, 34, 10, 4, -7]
    print(max_min_value(arr))