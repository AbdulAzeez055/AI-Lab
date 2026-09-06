"""A two-room vacuum agent with percept-driven actions."""


def ask(prompt, allowed):
    while True:
        answer = input(prompt).strip().upper()
        if answer in allowed:
            return answer
        print("Enter one of: " + ", ".join(allowed))


def clean(position, rooms):
    for visit in range(2):
        print(f"At {position}: {rooms[position]}")
        if rooms[position] == "DIRTY":
            print("Action: SUCK")
            rooms[position] = "CLEAN"
        if visit == 0:
            position = "B" if position == "A" else "A"
            print(f"Action: MOVE to {position}")
    print("Action: STOP")
    return position


def main():
    print("USN: 1BM24CS004")
    print("Two-room vacuum cleaner agent")
    start = ask("Start at (A/B): ", ("A", "B"))
    rooms = {
        room: ask(f"Room {room} (CLEAN/DIRTY): ", ("CLEAN", "DIRTY"))
        for room in ("A", "B")
    }
    end = clean(start, rooms)
    print(f"Final state: A={rooms['A']}, B={rooms['B']}")
    print(f"Final position: {end}")


if __name__ == "__main__":
    main()
