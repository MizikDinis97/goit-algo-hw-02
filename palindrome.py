from collections import deque


def is_palindrome(text: str) -> bool:
    cleaned = ""
    for ch in text:
        if ch != " ":
            cleaned += ch.lower()

    chars = deque()
    for ch in cleaned:
        chars.append(ch)

    while len(chars) > 1:
        left = chars.popleft()
        right = chars.pop()

        if left != right:
            return False
    return True


if __name__ == "__main__":
    tests = [
        "abba",
        "Anna",
        "Hello",
        "12321",
        "noon",
        "Казак",
    ]

    for t in tests:
        print(f"'{t}' -> {is_palindrome(t)}")
