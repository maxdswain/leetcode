# 242. Valid Anagram

from collections import defaultdict


def valid_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    counter_one = defaultdict(lambda: 0)
    counter_two = defaultdict(lambda: 0)

    for c1, c2 in zip(s, t, strict=True):
        counter_one[c1] += 1
        counter_two[c2] += 1

    return counter_one == counter_two
