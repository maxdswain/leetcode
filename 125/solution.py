# 125. Valid Palindrome


def is_palindrome(s: str) -> bool:
    string = s.lower()

    left, right = 0, len(s) - 1
    while left < right:
        left_char = string[left]
        if not left_char.isalnum():
            left += 1
            continue
        right_char = string[right]
        if not right_char.isalnum():
            right -= 1
            continue
        if left_char != right_char:
            return False
        left += 1
        right += 1

    return True
