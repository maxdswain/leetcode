# Average time complexity is O(nlog(n)), space complexity is O(1) - array is modified in-place


def partition(array: list[int], low: int, high: int) -> int:
    """Quick sort partition function.

    Choose a value as the pivot point and move other items so that lower values are on the left and higher values
    are on the right.
    """
    pivot = array[low]

    left, right = low, high
    while left < right:
        while array[left] <= pivot:
            left += 1  # Finds index of the first item that is less than or equal to the pivot starting from the left

        while array[right] > pivot:
            right -= 1  # Finds index of the first item that is greater than the pivot starting from the right

        if left < right:  # If left is before right, swap places of left and right items
            array[left], array[right] = array[right], array[left]

    array[low], array[right] = array[right], array[low]  # Swap pivot with right pointer
    return right  # Return the now place of the pivot index


def quick_sort(array: list[int], low: int = 0, high: int | None = None) -> None:
    if high is None:
        high = len(array) - 1

    if low < high:
        pivot_index = partition(array, low, high)  # Pivot is now in the right, sorted location
        quick_sort(array, low, pivot_index)  # Sort left side of the pivot
        quick_sort(array, pivot_index + 1, high)  # Sort right side of the pivot


if __name__ == "__main__":
    array = [64, 34, 25, 5, 22, 11, 90, 12]
    quick_sort(array)
    print(array)
