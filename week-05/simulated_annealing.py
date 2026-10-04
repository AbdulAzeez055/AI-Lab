"""Solve the 8-queens problem with simulated annealing."""

from math import exp
from random import Random


def conflicts(state):
    return sum(
        state[left] == state[right]
        or abs(state[left] - state[right]) == right - left
        for left in range(len(state))
        for right in range(left + 1, len(state))
    )


def anneal(size, seed=4, max_steps=6000):
    rng = Random(seed)
    state = [rng.randrange(size) for _ in range(size)]
    cost = conflicts(state)
    initial = state.copy()
    best, best_cost = state.copy(), cost
    temperature = 5.0
    for step in range(max_steps + 1):
        if cost == 0 or step == max_steps:
            return initial, best, best_cost, step
        col = rng.randrange(size)
        old_row = state[col]
        new_row = rng.randrange(size - 1)
        if new_row >= old_row:
            new_row += 1
        state[col] = new_row
        new_cost = conflicts(state)
        delta = new_cost - cost
        if delta <= 0 or rng.random() < exp(-delta / temperature):
            cost = new_cost
            if cost < best_cost:
                best, best_cost = state.copy(), cost
        else:
            state[col] = old_row
        temperature *= 0.998


def main():
    print("USN: 1BM24CS004")
    print("Simulated annealing | 8 queens | Seed: 4")
    start, best, cost, steps = anneal(8)
    print(f"Initial rows: {start}")
    print(f"Initial attacking pairs: {conflicts(start)}")
    print(f"Best rows:    {best}")
    print(f"Attacking pairs: {cost} | Proposals: {steps}")
    print("Solution found." if cost == 0 else "Step limit reached.")
    for row in range(len(best)):
        print(" ".join("Q" if value == row else "." for value in best))


if __name__ == "__main__":
    main()
