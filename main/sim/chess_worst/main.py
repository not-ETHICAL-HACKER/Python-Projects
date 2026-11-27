
import chess
import random
help(chess)

def choose_worst_move(board: chess.Board):
    moves = list(board.legal_moves)

    worst_move = None
    worst_score = float("inf")

    for move in moves:
        board.push(move)

        score = evaluate(board)

        board.pop()

        if score < worst_score:
            worst_score = score
            worst_move = move

    return worst_move

