"""
Implement a winning strategy for Rock Paper Scissors.
"""

import random

MOVES = ("R", "P", "S")
COUNTER = {"R": "P", "P": "S", "S": "R"}
QUINCY_SEQ = ("R", "P", "P", "S", "S")


def _new_state():
    return {
        "opponent_moves": [],
        "my_moves": [],
        "transitions": {},
        "my_transitions": {},
        "abbey_matches": 0,
        "abbey_total": 0,
        "mrugesh_matches": 0,
        "mrugesh_total": 0,
    }


def _update_transitions(state):
    moves = state["opponent_moves"]
    if len(moves) < 3:
        return
    key = (moves[-3], moves[-2])
    transitions = state["transitions"].setdefault(
        key, {"R": 0, "P": 0, "S": 0}
    )
    transitions[moves[-1]] += 1


def _predict_from_transitions(state):
    moves = state["opponent_moves"]
    if len(moves) < 2:
        return None
    key = (moves[-2], moves[-1])
    transitions = state["transitions"].get(key)
    if not transitions:
        return None
    return max(transitions, key=transitions.get)


def _predict_my_next(state):
    my_moves = state["my_moves"]
    if not my_moves:
        return None
    last = my_moves[-1]
    transitions = state["my_transitions"].get(last)
    if transitions and sum(transitions.values()) > 0:
        return max(transitions, key=transitions.get)
    return max(MOVES, key=my_moves.count)


def _predict_cycle(opponent_moves, max_len=5):
    if len(opponent_moves) < 2:
        return None
    for length in range(1, max_len + 1):
        if len(opponent_moves) < 2 * length:
            continue
        if opponent_moves[-2 * length : -length] == opponent_moves[-length:]:
            return opponent_moves[-length]
    return None


def _predict_quincy(opponent_moves):
    if len(opponent_moves) < 3:
        return None
    for i, move in enumerate(opponent_moves):
        if move != QUINCY_SEQ[i % len(QUINCY_SEQ)]:
            return None
    return QUINCY_SEQ[len(opponent_moves) % len(QUINCY_SEQ)]


def _kris_response_rate(state):
    my_moves = state["my_moves"]
    opponent_moves = state["opponent_moves"]
    sample = min(len(my_moves), len(opponent_moves))
    if sample < 2:
        return 0
    matches = 0
    total = 0
    for i in range(1, sample):
        if opponent_moves[i] == COUNTER.get(my_moves[i - 1]):
            matches += 1
        total += 1
    return matches / total if total else 0


def player(prev_play, opponent_history=[]):
    """
    Decide the next move.

    Parameters
    - prev_play: the opponent's previous move ("R", "P", "S"), or "" on the
      first move.
    - opponent_history: a persistent list you can use to store information
      across games.
    """
    if prev_play == "" or not hasattr(player, "state"):
        player.state = _new_state()
        opponent_history.clear()

    state = player.state

    if prev_play in MOVES:
        opponent_history.append(prev_play)
        state["opponent_moves"].append(prev_play)
        _update_transitions(state)

        predicted_my = _predict_my_next(state)
        if predicted_my:
            expected_abbey = COUNTER[predicted_my]
            state["abbey_total"] += 1
            if prev_play == expected_abbey:
                state["abbey_matches"] += 1

        if state["my_moves"]:
            recent = state["my_moves"][-10:]
            common = max(MOVES, key=recent.count)
            expected_mrugesh = COUNTER[common]
            state["mrugesh_total"] += 1
            if prev_play == expected_mrugesh:
                state["mrugesh_matches"] += 1

    predicted = None
    kris_rate = _kris_response_rate(state)
    abbey_rate = (
        state["abbey_matches"] / state["abbey_total"]
        if state["abbey_total"]
        else 0
    )
    mrugesh_rate = (
        state["mrugesh_matches"] / state["mrugesh_total"]
        if state["mrugesh_total"]
        else 0
    )

    cycle_guess = _predict_cycle(state["opponent_moves"], max_len=5)
    quincy_guess = _predict_quincy(state["opponent_moves"])

    if kris_rate > 0.7 and state["my_moves"]:
        last_my = state["my_moves"][-1]
        predicted = COUNTER[last_my]
    elif quincy_guess:
        predicted = quincy_guess
    elif cycle_guess and len(state["opponent_moves"]) >= 10:
        predicted = cycle_guess
    elif mrugesh_rate > 0.55 and state["my_moves"] and state["mrugesh_total"] >= 20:
        recent = state["my_moves"][-10:]
        common = max(MOVES, key=recent.count)
        predicted = COUNTER[common]
    elif len(state["my_moves"]) >= 6:
        predicted_my = _predict_my_next(state)
        if predicted_my:
            predicted = COUNTER[predicted_my]
    else:
        predicted = _predict_from_transitions(state)

    if predicted is None and state["opponent_moves"]:
        predicted = max(MOVES, key=state["opponent_moves"].count)

    if predicted is None:
        choice = random.choice(MOVES)
    else:
        choice = COUNTER[predicted]

    state["my_moves"].append(choice)
    if len(state["my_moves"]) >= 2:
        prev_my = state["my_moves"][-2]
        curr_my = state["my_moves"][-1]
        transitions = state["my_transitions"].setdefault(
            prev_my, {"R": 0, "P": 0, "S": 0}
        )
        transitions[curr_my] += 1
    return choice
