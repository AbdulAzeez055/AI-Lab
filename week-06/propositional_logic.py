"""Check entailment by enumerating all truth assignments."""

from itertools import product


def implies(left, right):
    return not left or right


def models():
    for p, q, r in product((False, True), repeat=3):
        rules = implies(q, p), implies(p, not q), q or r
        yield (p, q, r), rules, all(rules)


def truth(value):
    return "T" if value else "F"


def main():
    print("USN: 1BM24CS004")
    print("KB: (Q -> P) AND (P -> NOT Q) AND (Q OR R)")
    print("Query: R")
    print("P Q R | Q->P  P->~Q  Q OR R | KB")
    print("----------------------------------")
    entails = True
    for (p, q, r), (first, second, third), kb in models():
        values = " ".join(map(truth, (p, q, r)))
        print(f"{values} | {truth(first):<5} {truth(second):<6} "
              f"{truth(third):<6} | {truth(kb)}")
        if kb and not r:
            entails = False
    print(f"Does KB entail R? {'Yes' if entails else 'No'}")


if __name__ == "__main__":
    main()
