"""Forward chaining over function-free first-order Horn rules."""

FACTS = {
    ("American", "Robert"), ("American", "John"),
    ("Missile", "T1"), ("Missile", "M2"), ("Drone", "D1"),
    ("Owns", "A", "T1"), ("Owns", "A", "D1"), ("Owns", "B", "M2"),
    ("Enemy", "A", "America"), ("Ally", "B", "America"),
    ("SuppliedBy", "Robert", "T1", "A"),
    ("SuppliedBy", "Robert", "D1", "A"),
    ("SuppliedBy", "John", "M2", "B"),
}
RULES = (
    ((("Missile", "?x"),), ("Weapon", "?x")),
    ((("Drone", "?x"),), ("Weapon", "?x")),
    ((("Enemy", "?c", "America"),), ("Hostile", "?c")),
    ((("SuppliedBy", "?p", "?w", "?c"), ("Weapon", "?w"),
      ("Owns", "?c", "?w")), ("Sells", "?p", "?w", "?c")),
    ((("American", "?p"), ("Sells", "?p", "?w", "?c"),
      ("Weapon", "?w"), ("Hostile", "?c")), ("Criminal", "?p")),
)


def match(pattern, fact, bindings):
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None
    extended = bindings.copy()
    for term, value in zip(pattern[1:], fact[1:]):
        if term.startswith("?"):
            if extended.setdefault(term, value) != value:
                return None
        elif term != value:
            return None
    return extended


def substitutions(premises, facts, bindings):
    if not premises:
        yield bindings
        return
    for fact in facts:
        updated = match(premises[0], fact, bindings)
        if updated is not None:
            yield from substitutions(premises[1:], facts, updated)


def forward_chain(initial, rules):
    facts = set(initial)
    while True:
        added = {
            tuple(binding.get(term, term) for term in conclusion)
            for premises, conclusion in rules
            for binding in substitutions(premises, facts, {})
        } - facts
        if not added:
            return facts
        for fact in sorted(added):
            print(f"Inferred: {format_atom(fact)}")
        facts.update(added)


def format_atom(atom):
    return f"{atom[0]}({', '.join(atom[1:])})"


def main():
    print("USN: 1BM24CS004")
    print("First-order forward chaining")
    closure = forward_chain(FACTS, RULES)
    queries = (("Criminal", "Robert"), ("Criminal", "John"),
               ("Hostile", "A"), ("Hostile", "B"), ("Weapon", "D1"))
    print("Query results")
    for query in queries:
        result = "Proved" if query in closure else "Not proved"
        print(f"  {format_atom(query)}: {result}")


if __name__ == "__main__":
    main()
