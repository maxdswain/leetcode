# 1. Two Sum


def two_sum(nums: list[int], target: int) -> int:
    seen = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return seen[complement], index
        seen[num] = index
