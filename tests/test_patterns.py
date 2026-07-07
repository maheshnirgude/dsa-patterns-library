from patterns.two_pointers import pair_with_target, remove_duplicates
from patterns.sliding_window import max_sum_subarray, longest_substring_k_distinct
from patterns.graph_traversal import bfs_shortest_path, count_islands


def test_pair_with_target():
    assert pair_with_target([1, 2, 4, 6, 10], 8) == (1, 3)
    assert pair_with_target([1, 2, 3], 100) is None


def test_remove_duplicates():
    nums = [1, 1, 2, 3, 3, 3]
    assert remove_duplicates(nums) == 3


def test_max_sum_subarray():
    assert max_sum_subarray([2, 1, 5, 1, 3, 2], 3) == 9


def test_longest_substring_k_distinct():
    assert longest_substring_k_distinct("araaci", 2) == 4


def test_bfs_shortest_path():
    g = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
    assert bfs_shortest_path(g, "a", "d") == ["a", "b", "d"]


def test_count_islands():
    assert count_islands([[1, 1, 0], [0, 1, 0], [0, 0, 1]]) == 2
