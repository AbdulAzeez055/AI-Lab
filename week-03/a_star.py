"""Solve the 8-puzzle using A* with Manhattan distance."""

from heapq import heappop, heappush
from itertools import count

START = (1, 2, 3, 4, 0, 6, 7, 5, 8)
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            other = nr * 3 + nc
            board = list(state)
            board[blank], board[other] = board[other], board[blank]
            yield tuple(board)


def manhattan(state, targets):
    distance = 0
    for index, tile in enumerate(state):
        if tile:
            row, col = divmod(index, 3)
            goal_row, goal_col = targets[tile]
            distance += abs(row - goal_row) + abs(col - goal_col)
    return distance


def a_star(start, goal):
    targets = {tile: divmod(i, 3) for i, tile in enumerate(goal)}
    order = count()
    frontier = [(manhattan(start, targets), next(order), 0, start)]
    cost = {start: 0}
    parent = {start: None}
    while frontier:
        _, _, moves, state = heappop(frontier)
        if moves != cost[state]:
            continue
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]
        for child in neighbors(state):
            new_cost = moves + 1
            if new_cost < cost.get(child, float("inf")):
                cost[child] = new_cost
                parent[child] = state
                priority = new_cost + manhattan(child, targets)
                heappush(frontier, (priority, next(order), new_cost, child))
    return None


def main():
    print("USN: 1BM24CS004")
    print("A* search | 8-puzzle | . denotes the blank")
    path = a_star(START, GOAL)
    if path is None:
        print("No solution.")
        return
    print(f"Optimal solution: {len(path) - 1} moves")
    targets = {tile: divmod(i, 3) for i, tile in enumerate(GOAL)}
    for step, state in enumerate(path):
        h = manhattan(state, targets)
        print(f"Step {step} (g={step}, h={h}, f={step + h})")
        tiles = [str(tile) if tile else "." for tile in state]
        for index in (0, 3, 6):
            print("  " + " ".join(tiles[index:index + 3]))


if __name__ == "__main__":
    main()
