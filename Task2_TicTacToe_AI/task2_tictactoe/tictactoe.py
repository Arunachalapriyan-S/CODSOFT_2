"""CODSOFT AI Internship - Task 2: Unbeatable Tic-Tac-Toe using Minimax + Alpha-Beta pruning."""
import sys

WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
AI, HUMAN = "O", "X"


def winner(b):
    for a, c, d in WINS:
        if b[a] != " " and b[a] == b[c] == b[d]:
            return b[a]
    return "draw" if " " not in b else None


def minimax(b, is_ai, alpha, beta, depth):
    w = winner(b)
    if w == AI: return 10 - depth
    if w == HUMAN: return depth - 10
    if w == "draw": return 0
    if is_ai:
        best = -99
        for i in range(9):
            if b[i] == " ":
                b[i] = AI
                best = max(best, minimax(b, False, alpha, beta, depth + 1))
                b[i] = " "
                alpha = max(alpha, best)
                if beta <= alpha: break
        return best
    best = 99
    for i in range(9):
        if b[i] == " ":
            b[i] = HUMAN
            best = min(best, minimax(b, True, alpha, beta, depth + 1))
            b[i] = " "
            beta = min(beta, best)
            if beta <= alpha: break
    return best


def best_move(b):
    best_i, best_s = None, None
    for i in range(9):
        if b[i] == " ":
            b[i] = AI
            s = minimax(b, False, -99, 99, 1)
            b[i] = " "
            if best_s is None or s > best_s:
                best_i, best_s = i, s
    return best_i


def show(b):
    rows = [" | ".join(b[r*3:r*3+3]) for r in range(3)]
    print("\n" + "\n---------\n".join(rows) + "\n")


def self_test():
    """Prove the AI never loses: try every possible human line of play, human moving first."""
    results = {"AI wins": 0, "draw": 0, "AI loses": 0}
    def play(b, human_turn):
        w = winner(b)
        if w:
            results["AI wins" if w == AI else "AI loses" if w == HUMAN else "draw"] += 1
            return
        if human_turn:
            for i in range(9):
                if b[i] == " ":
                    b[i] = HUMAN; play(b, False); b[i] = " "
        else:
            m = best_move(b); b[m] = AI; play(b, True); b[m] = " "
    play([" "]*9, True)
    print("Exhaustive test vs all human strategies:", results)


def main():
    if "--test" in sys.argv:
        return self_test()
    b = [" "] * 9
    print("Tic-Tac-Toe: you are X, AI is O. Enter a position 1-9:\n1 | 2 | 3\n---------\n4 | 5 | 6\n---------\n7 | 8 | 9")
    turn_human = input("Do you want to go first? (y/n): ").strip().lower() != "n"
    while not winner(b):
        if turn_human:
            try:
                p = int(input("Your move (1-9): ")) - 1
                if not 0 <= p <= 8 or b[p] != " ": raise ValueError
            except ValueError:
                print("Invalid move, try again."); continue
            b[p] = HUMAN
        else:
            b[best_move(b)] = AI
            print("AI plays:")
        show(b)
        turn_human = not turn_human
    w = winner(b)
    print("It's a draw!" if w == "draw" else ("You win!" if w == HUMAN else "AI wins!"))


if __name__ == "__main__":
    main()
