# 283. Move Zeroes


def move_zeros(nums: list[int]) -> None:
    left = 0

    for right in range(len(nums)):
        if nums[right] != 0:
            # Swap item in left and right pointers
            nums[right], nums[left] = nums[left], nums[right]
            left += 1
