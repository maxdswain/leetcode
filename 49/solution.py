# 49. Group Anagrams

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    anagrams = defaultdict(list)
    for string in strs:
        sorted_string = "".join(sorted(string))
        anagrams[sorted_string].append(string)

    return anagrams.values()
