"""Two-pointer patterns."""


def pair_with_target(nums: list[int], target: int) -> tuple[int, int] | None:
    """Return indices of a pair summing to target in a SORTED list. O(n)."""
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return lo, hi
        if s < target:
            lo += 1
        else:
            hi -= 1
    return None


def remove_duplicates(nums: list[int]) -> int:
    """In-place dedupe of a sorted list; returns new length. O(n)."""
    write = 0
    for read in range(len(nums)):
        if read == 0 or nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write
