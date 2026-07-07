"""Sliding-window patterns."""


def max_sum_subarray(nums: list[int], k: int) -> int:
    """Max sum of any contiguous window of size k. O(n)."""
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best


def longest_substring_k_distinct(s: str, k: int) -> int:
    """Longest substring with at most k distinct chars. O(n)."""
    counts: dict[str, int] = {}
    left = best = 0
    for right, ch in enumerate(s):
        counts[ch] = counts.get(ch, 0) + 1
        while len(counts) > k:
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best
