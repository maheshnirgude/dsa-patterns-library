"""BFS / DFS patterns."""
from collections import deque


def bfs_shortest_path(graph: dict, start, goal) -> list | None:
    """Unweighted shortest path via BFS. O(V + E)."""
    queue = deque([[start]])
    seen = {start}
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        for nxt in graph.get(node, []):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(path + [nxt])
    return None


def count_islands(grid: list[list[int]]) -> int:
    """Number of connected 1-regions via iterative DFS. O(rows*cols)."""
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in seen:
                islands += 1
                stack = [(r, c)]
                while stack:
                    y, x = stack.pop()
                    if 0 <= y < rows and 0 <= x < cols and grid[y][x] == 1 and (y, x) not in seen:
                        seen.add((y, x))
                        stack.extend([(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)])
    return islands
