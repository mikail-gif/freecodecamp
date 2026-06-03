import random

MOVES = ("R", "P", "S")


def beats(move_a, move_b):
    return (
        (move_a == "R" and move_b == "S")
        or (move_a == "P" and move_b == "R")
        or (move_a == "S" and move_b == "P")
    )


def play(player1, player2, num_games=1000, verbose=False):
    p1_prev = ""
    p2_prev = ""
    p1_state = []
    p2_state = []

    p1_moves = []
    p2_moves = []

    p1_wins = 0
    p2_wins = 0
    ties = 0

    for _ in range(num_games):
        p1_play = player1(p2_prev, p1_state)
        p2_play = player2(p1_prev, p2_state)

        if p1_play not in MOVES:
            p1_play = "R"
        if p2_play not in MOVES:
            p2_play = "R"

        p1_moves.append(p1_play)
        p2_moves.append(p2_play)

        if beats(p1_play, p2_play):
            p1_wins += 1
        elif beats(p2_play, p1_play):
            p2_wins += 1
        else:
            ties += 1

        p1_prev = p1_play
        p2_prev = p2_play

        if verbose:
            print(f"p1: {p1_play} | p2: {p2_play}")

    games = p1_wins + p2_wins + ties
    win_rate = p1_wins / games if games else 0

    return {
        "p1_wins": p1_wins,
        "p2_wins": p2_wins,
        "ties": ties,
        "win_rate": win_rate,
    }


def random_player(prev_play, opponent_history=[]):
    if prev_play in MOVES:
        opponent_history.append(prev_play)
    return random.choice(MOVES)


def quincy(prev_play, opponent_history=[], sequence=None):
    if sequence is None:
        sequence = ["R", "P", "P", "S", "S"]
    if prev_play in MOVES:
        opponent_history.append(prev_play)
    return sequence[len(opponent_history) % len(sequence)]


def kris(prev_play, opponent_history=[]):
    if prev_play in MOVES:
        opponent_history.append(prev_play)

    if prev_play == "":
        return random.choice(MOVES)

    if prev_play == "R":
        return "P"
    if prev_play == "P":
        return "S"
    return "R"


def mrugesh(prev_play, opponent_history=[]):
    if prev_play in MOVES:
        opponent_history.append(prev_play)

    if len(opponent_history) < 1:
        return random.choice(MOVES)

    recent = opponent_history[-10:]
    guess = max(MOVES, key=recent.count)

    if guess == "R":
        return "P"
    if guess == "P":
        return "S"
    return "R"


def abbey(prev_play, opponent_history=[]):
    if prev_play in MOVES:
        opponent_history.append(prev_play)

    if len(opponent_history) < 2:
        return random.choice(MOVES)

    last = opponent_history[-1]
    counts = {"R": 0, "P": 0, "S": 0}
    for i in range(len(opponent_history) - 1):
        if opponent_history[i] == last:
            next_move = opponent_history[i + 1]
            counts[next_move] += 1

    guess = max(counts, key=counts.get)

    if guess == "R":
        return "P"
    if guess == "P":
        return "S"
    return "R"


def human_player(prev_play, opponent_history=[]):
    if prev_play in MOVES:
        opponent_history.append(prev_play)

    move = ""
    while move not in MOVES:
        move = input("Play a move (R/P/S): ").strip().upper()
    return move
