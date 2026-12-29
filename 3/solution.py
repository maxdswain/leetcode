# 3. Longest Substring Without Repeating Characters


def length_of_longest_substring(string: str) -> int:
    seen: set[str] = set()
    longest = -1
    left = 0

    for s in string:
        while s in seen:
            seen.remove(string[left])
            left += 1
        seen.add(s)

        longest = max(longest, len(seen))

    return longest
