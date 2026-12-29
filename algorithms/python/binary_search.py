def binary_search(array: list[int], target: int) -> int:
    left = 0
    right = len(array) - 1
    while left <= right:
        middle = left + (right - left) // 2
        if array[middle] < target:
            left = middle + 1
        elif array[middle] > target:
            right = middle - 1
        else:
            return middle
    raise RuntimeError
