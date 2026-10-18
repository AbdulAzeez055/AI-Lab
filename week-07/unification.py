"""Find a most general unifier for two first-order terms."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Compound:
    symbol: str
    args: tuple

    def __str__(self):
        return f"{self.symbol}({', '.join(map(str, self.args))})"


def is_variable(term):
    return isinstance(term, str) and term.startswith("?")


def apply(term, bindings):
    if isinstance(term, Compound):
        return Compound(term.symbol,
                        tuple(apply(arg, bindings) for arg in term.args))
    if term in bindings:
        return apply(bindings[term], bindings)
    return term


def occurs(variable, term):
    if isinstance(term, Compound):
        return any(occurs(variable, arg) for arg in term.args)
    return variable == term


def unify(first, second):
    pending = [(first, second)]
    bindings = {}
    while pending:
        left, right = pending.pop()
        left, right = apply(left, bindings), apply(right, bindings)
        if left == right:
            continue
        if is_variable(right) and not is_variable(left):
            left, right = right, left
        if is_variable(left):
            if occurs(left, right):
                return None
            bindings[left] = right
        elif isinstance(left, Compound) and isinstance(right, Compound):
            if left.symbol != right.symbol or len(left.args) != len(right.args):
                return None
            pending.extend(reversed(list(zip(left.args, right.args))))
        else:
            return None
    return {var: apply(term, bindings) for var, term in bindings.items()}


def main():
    examples = (
        (Compound("Likes", ("?x", "Mango")),
         Compound("Likes", ("Asha", "?y"))),
        (Compound("P", ("?x",)), Compound("Q", ("Asha",))),
        (Compound("P", ("?x",)), Compound("P", ("Asha", "Mango"))),
        (Compound("P", ("?x",)), Compound("P", (Compound("f", ("?x",)),))),
    )
    print("USN: 1BM24CS004")
    print("First-order unification | ? marks a variable")
    for left, right in examples:
        print(f"Unify {left} and {right}")
        bindings = unify(left, right)
        if bindings is None:
            print("  Failure")
        else:
            pairs = ", ".join(f"{var} = {term}"
                              for var, term in sorted(bindings.items()))
            print("  MGU: {" + pairs + "}")
            print(f"  Unified term: {apply(left, bindings)}")


if __name__ == "__main__":
    main()
