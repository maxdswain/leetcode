# 424. Longest Repeating Character Replacement

from collections import defaultdict


def longest_repeating_character_replacement(s: str, k: int) -> int:
    counter: dict[str, int] = defaultdict(lambda: 0)
    left = 0
    longest = 0
    max_count = 0

    for right, substring in enumerate(s, start=1):
        counter[substring] += 1

        max_count = max(max_count, counter[substring])
        length = right - left

        if length - max_count > k:
            counter[s[left]] -= 1
            left += 1
            length -= 1

        longest = max(length, longest)


if __name__ == "__main__":
    longest_repeating_character_replacement("AABABBA", 1)
