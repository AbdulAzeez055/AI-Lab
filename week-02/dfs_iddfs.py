"""Solve the 8-puzzle with DFS and iterative deepening DFS."""

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (1, 2, 3, 4, 0, 6, 7, 5, 8)


def neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            index = nr * 3 + nc
            board = list(state)
            board[blank], board[index] = board[index], board[blank]
            yield tuple(board)


def parity(state):
    tiles = [tile for tile in state if tile]
    return sum(a > b for i, a in enumerate(tiles)
               for b in tiles[i + 1:]) % 2


def dfs(start, goal):
    stack = [start]
    parent = {start: None}
    while stack:
        state = stack.pop()
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]
        for child in reversed(list(neighbors(state))):
            if child not in parent:
                parent[child] = state
                stack.append(child)
    return None


def depth_limited(state, goal, limit, path, on_path):
    if state == goal:
        return path.copy()
    if limit == 0:
        return None
    for child in neighbors(state):
        if child in on_path:
            continue
        path.append(child)
        on_path.add(child)
        result = depth_limited(child, goal, limit - 1, path, on_path)
        if result is not None:
            return result
        on_path.remove(child)
        path.pop()
    return None


def iddfs(start, goal):
    if parity(start) != parity(goal):
        return None
    # The maximum optimal solution length for a 3x3 puzzle is 31.
    for limit in range(32):
        path = depth_limited(start, goal, limit, [start], {start})
        if path is not None:
            return path
    return None


def main():
    print("USN: 1BM24CS004")
    print("8-puzzle | DFS and IDDFS | . denotes the blank")
    for search in (dfs, iddfs):
        path = search(START, GOAL)
        if path is None:
            print(f"{search.__name__.upper()}: no solution")
            continue
        print(f"{search.__name__.upper()}: {len(path) - 1} moves")
        for step, state in enumerate(path):
            tiles = [str(tile) if tile else "." for tile in state]
            rows = [" ".join(tiles[i:i + 3]) for i in (0, 3, 6)]
            print(f"  Step {step}: " + " / ".join(rows))


if __name__ == "__main__":
    main()
