"""Prove queries by resolution after grounding function-free clauses."""

from itertools import combinations, product

# A literal is (predicate, argument, is_positive).
KB = (
    (("Human", "?x", False), ("Mortal", "?x", True)),
    (("Greek", "?x", False), ("Human", "?x", True)),
    (("Philosopher", "?x", False), ("Human", "?x", True)),
    (("Mortal", "?x", False), ("NeedsFood", "?x", True)),
    (("Immortal", "?x", False), ("Mortal", "?x", False)),
    (("Robot", "?x", False), ("Human", "?x", False)),
    (("Greek", "Socrates", True),),
    (("Philosopher", "Plato", True),),
    (("Robot", "R2D2", True),),
)


def opposite(literal):
    predicate, term, positive = literal
    return predicate, term, not positive


def ground(clauses, constants):
    result = set()
    for clause in clauses:
        variables = sorted({term for _, term, _ in clause
                            if term.startswith("?")})
        for values in product(constants, repeat=len(variables)):
            bindings = dict(zip(variables, values))
            result.add(frozenset(
                (pred, bindings.get(term, term), sign)
                for pred, term, sign in clause
            ))
    return result


def resolve(left, right):
    for literal in left:
        complement = opposite(literal)
        if complement in right:
            resolvent = (left - {literal}) | (right - {complement})
            if not any(opposite(item) in resolvent for item in resolvent):
                yield resolvent


def entails(kb, query):
    constants = {term for clause in kb for _, term, _ in clause
                 if not term.startswith("?")} | {query[1]}
    clauses = ground(kb, sorted(constants)) | {frozenset({opposite(query)})}
    checked = set()
    while True:
        added = set()
        for left, right in combinations(clauses, 2):
            pair = frozenset({left, right})
            if pair in checked:
                continue
            checked.add(pair)
            for resolvent in resolve(left, right):
                if not resolvent:
                    return True
                added.add(resolvent)
        added -= clauses
        if not added:
            return False
        clauses.update(added)


def main():
    print("USN: 1BM24CS004")
    print("First-order resolution | Proof by contradiction")
    queries = (("Mortal", "Socrates", True), ("NeedsFood", "Plato", True),
               ("Immortal", "Socrates", False), ("Mortal", "R2D2", True))
    for query in queries:
        pred, term, positive = query
        label = ("" if positive else "NOT ") + f"{pred}({term})"
        verdict = "Proved (empty clause)" if entails(KB, query) else "Not proved"
        print(f"{label}: {verdict}")


if __name__ == "__main__":
    main()
