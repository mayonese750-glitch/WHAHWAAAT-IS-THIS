import math
import random

ROWS = 6
COLS = 7
PLAYER = 1
AI = 2
EMPTY = 0
DEPTH = 4


def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]


def print_board(board):
    for row in board:
        print("| " + " ".join(str(cell) for cell in row) + " |")
    print("  " + " ".join(str(i) for i in range(COLS)))


def valid_moves(board):
    return [c for c in range(COLS) if board[0][c] == EMPTY]


def drop_piece(board, col, piece):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == EMPTY:
            board[r][col] = piece
            return


def winning(board, piece):
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c + i] == piece for i in range(4)):
                return True

    for c in range(COLS):
        for r in range(ROWS - 3):
            if all(board[r + i][c] == piece for i in range(4)):
                return True

    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r + i][c + i] == piece for i in range(4)):
                return True

    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r - i][c + i] == piece for i in range(4)):
                return True

    return False


def evaluate_window(window, piece):
    score = 0
    opp = PLAYER if piece == AI else AI

    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count(EMPTY) == 1:
        score += 5
    elif window.count(piece) == 2 and window.count(EMPTY) == 2:
        score += 2

    if window.count(opp) == 3 and window.count(EMPTY) == 1:
        score -= 4

    return score


def score_position(board, piece):
    score = 0

    center = [board[r][COLS // 2] for r in range(ROWS)]
    score += center.count(piece) * 3

    for r in range(ROWS):
        for c in range(COLS - 3):
            window = board[r][c:c + 4]
            score += evaluate_window(window, piece)

    for c in range(COLS):
        col = [board[r][c] for r in range(ROWS)]
        for r in range(ROWS - 3):
            score += evaluate_window(col[r:r + 4], piece)

    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r + i][c + i] for i in range(4)]
            score += evaluate_window(window, piece)

    for r in range(3, ROWS):
        for c in range(COLS - 3):
            window = [board[r - i][c + i] for i in range(4)]
            score += evaluate_window(window, piece)

    return score


def is_terminal(board):
    return winning(board, PLAYER) or winning(board, AI) or len(valid_moves(board)) == 0


def minimax(board, depth, alpha, beta, maximizing):
    moves = valid_moves(board)
    terminal = is_terminal(board)

    if depth == 0 or terminal:
        if terminal:
            if winning(board, AI):
                return None, 10**9
            elif winning(board, PLAYER):
                return None, -10**9
            else:
                return None, 0
        return None, score_position(board, AI)

    if maximizing:
        value = -math.inf
        best_col = random.choice(moves)
        for col in moves:
            temp = [row[:] for row in board]
            drop_piece(temp, col, AI)
            new_score = minimax(temp, depth - 1, alpha, beta, False)[1]
            if new_score > value:
                value = new_score
                best_col = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_col, value
    else:
        value = math.inf
        best_col = random.choice(moves)
        for col in moves:
            temp = [row[:] for row in board]
            drop_piece(temp, col, PLAYER)
            new_score = minimax(temp, depth - 1, alpha, beta, True)[1]
            if new_score < value:
                value = new_score
                best_col = col
            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_col, value


def game():
    board = create_board()
    turn = random.choice([PLAYER, AI])

    while True:
        print_board(board)

        if turn == PLAYER:
            try:
                col = int(input("Ваш ход (0-6): "))
            except ValueError:
                continue
            if col in valid_moves(board):
                drop_piece(board, col, PLAYER)
                if winning(board, PLAYER):
                    print_board(board)
                    print("Вы победили!")
                    return
                turn = AI
        else:
            col, _ = minimax(board, DEPTH, -math.inf, math.inf, True)
            drop_piece(board, col, AI)
            if winning(board, AI):
                print_board(board)
                print("Победил ИИ")
                return
            turn = PLAYER

        if len(valid_moves(board)) == 0:
            print("Ничья")
            return


def main():
    import msvcrt
    while True:
        game()
        print("\nGame over. Play again?")
        print("Нажмите Enter — играть снова | Esc — выход")
        key = msvcrt.getch()
        if key == b'\x1b':  # Esc
            print("Выход из игры")
            break
        elif key == b'\r':  # Enter
            print("\nНовая игра!\n")
            continue
        else:
            break


if __name__ == "__main__":
    main()
