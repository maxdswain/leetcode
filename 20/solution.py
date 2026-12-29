# 20. Valid Parentheses


def is_valid(s: str) -> bool:
    if len(s) % 2:
        return False

    brackets = {")": "(", "]": "[", "}": "{"}
    stack = []
    for string in s:
        if string in brackets:
            if not stack or brackets[string] != stack[-1]:
                return False
            del stack[-1]
            continue
        stack.append(string)

    return not stack
