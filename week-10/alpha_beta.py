"""Evaluate a minimax game tree with alpha-beta pruning."""

from math import inf

TREE = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]],
]


def evaluate(tree, maximizing, alpha, beta, trace, path):
    if isinstance(tree, int):
        return tree
    value = -inf if maximizing else inf
    for index, child in enumerate(tree, 1):
        child_value = evaluate(
            child, not maximizing, alpha, beta, trace, (*path, index)
        )
        if maximizing:
            value = max(value, child_value)
            alpha = max(alpha, value)
        else:
            value = min(value, child_value)
            beta = min(beta, value)
        if alpha >= beta:
            skipped = len(tree) - index
            if skipped:
                label = ".".join(map(str, path))
                role = "MAX" if maximizing else "MIN"
                trace.append(f"{role} at {label}: skipped {skipped} "
                             f"(alpha={alpha}, beta={beta})")
            break
    return value


def choose_branch(tree, trace):
    best_branch, best_value = None, -inf
    for branch, child in enumerate(tree, 1):
        value = evaluate(child, False, best_value, inf, trace, (branch,))
        if value > best_value:
            best_branch, best_value = branch, value
    return best_branch, best_value


def main():
    print("USN: 1BM24CS004")
    print("Alpha-beta pruning | MAX at the root")
    print(f"Game tree: {TREE}")
    trace = []
    branch, value = choose_branch(TREE, trace)
    for line in trace:
        print(line)
    print(f"Chosen branch: {branch}")
    print(f"Optimal root value: {value}")


if __name__ == "__main__":
    main()
