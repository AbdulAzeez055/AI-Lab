"""Steepest-descent hill climbing for the 4-queens problem."""


def conflicts(state):
    return sum(
        state[left] == state[right]
        or abs(state[left] - state[right]) == right - left
        for left in range(len(state))
        for right in range(left + 1, len(state))
    )


def hill_climb(start):
    state = list(start)
    while True:
        cost = conflicts(state)
        print(f"Rows by column: {state} | Attacking pairs: {cost}")
        if cost == 0:
            return state, True

        best_state, best_cost = state, cost
        for col, current_row in enumerate(state):
            for row in range(len(state)):
                if row == current_row:
                    continue
                candidate = state.copy()
                candidate[col] = row
                candidate_cost = conflicts(candidate)
                if candidate_cost < best_cost:
                    best_state, best_cost = candidate, candidate_cost
        if best_cost == cost:
            return state, False
        state = best_state


def main():
    print("USN: 1BM24CS004")
    print("Hill climbing | 4 queens")
    state, solved = hill_climb([0, 0, 0, 1])
    print("Solution found." if solved else "Stopped at a local optimum.")
    for row in range(len(state)):
        print(" ".join("Q" if value == row else "." for value in state))


if __name__ == "__main__":
    main()
