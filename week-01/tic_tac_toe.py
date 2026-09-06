"""Play as X against an O player that uses minimax."""

USN = "1BM24CS004"
LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def winner(board):
    for first, second, third in LINES:
        if board[first] and board[first] == board[second] == board[third]:
            return board[first]
    return None


def available(board):
    return [index for index, square in enumerate(board) if not square]


def minimax(board, turn, depth):
    result = winner(board)
    if result == "O":
        return 10 - depth
    if result == "X":
        return depth - 10
    moves = available(board)
    if not moves:
        return 0

    next_turn = "X" if turn == "O" else "O"
    scores = []
    for move in moves:
        board[move] = turn
        scores.append(minimax(board, next_turn, depth + 1))
        board[move] = ""
    return max(scores) if turn == "O" else min(scores)


def computer_move(board):
    best_score = -float("inf")
    best_move = None
    for move in available(board):
        board[move] = "O"
        score = minimax(board, "X", 1)
        board[move] = ""
        if score > best_score:
            best_score, best_move = score, move
    return best_move


def show(board):
    cells = [cell or str(i + 1) for i, cell in enumerate(board)]
    for start in range(0, 9, 3):
        print(" | ".join(cells[start:start + 3]))


def main():
    board = [""] * 9
    turn = "X"
    print(f"USN: {USN}")
    print("Tic-tac-toe | You: X | Computer: O")
    show(board)
    while available(board) and not winner(board):
        if turn == "X":
            try:
                move = int(input("Your move (1-9): ")) - 1
            except ValueError:
                move = -1
            if move not in available(board):
                print("Choose an empty square from 1 to 9.")
                continue
        else:
            move = computer_move(board)
            print(f"Computer chooses {move + 1}.")
        board[move] = turn
        show(board)
        turn = "O" if turn == "X" else "X"
    result = winner(board)
    print(f"Winner: {result}" if result else "Draw.")


if __name__ == "__main__":
    main()
