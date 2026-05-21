def fixed_window(arr: list, k: int) -> list:
    """Return the maximum sum of every contiguous subarray of length k."""
    if k > len(arr):
        return []

    window_sum = sum(arr[:k])
    result = [window_sum]

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        result.append(window_sum)

    return result


def min_window_size(arr: list, target: int) -> int:
    """Return the length of the smallest contiguous subarray whose sum >= target.

    Returns 0 if no such subarray exists.
    """
    left = 0
    current = 0
    best = float("inf")

    for right in range(len(arr)):
        current += arr[right]
        while current >= target:
            best = min(best, right - left + 1)
            current -= arr[left]
            left += 1

    return 0 if best == float("inf") else best


def longest_unique_substr(s: str) -> int:
    """Return the length of the longest substring without repeating characters."""
    seen = {}
    left = 0
    best = 0

    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        best = max(best, right - left + 1)

    return best


def test_fixed_window():
    assert fixed_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, -1, 1, 5, 14, 16]
    assert fixed_window([2, 4, 6, 8], 2) == [6, 10, 14]
    assert fixed_window([5], 1) == [5]
    assert fixed_window([1, 2], 3) == []


def test_min_window_size():
    assert min_window_size([2, 3, 1, 2, 4, 3], 7) == 2
    assert min_window_size([1, 4, 4], 4) == 1
    assert min_window_size([1, 1, 1, 1, 1], 11) == 0
    assert min_window_size([1, 2, 3, 4, 5], 15) == 5


def test_longest_unique_substr():
    assert longest_unique_substr("abcabcbb") == 3
    assert longest_unique_substr("bbbbb") == 1
    assert longest_unique_substr("pwwkew") == 3
    assert longest_unique_substr("") == 0
    assert longest_unique_substr("abcdef") == 6
