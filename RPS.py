import random

def detect_cycle(history):
    for cycle_len in range(1, len(history)//2 + 1):
        if history[-cycle_len:] == history[-2*cycle_len:-cycle_len]:
            next_index = len(history) % cycle_len
            return history[-cycle_len:][next_index]
    return None

def player(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)

    if not opponent_history:
        return random.choice(["R", "P", "S"])

    cycle_move = detect_cycle(opponent_history)
    if cycle_move:
        predicted = cycle_move
    else:
        r_count = opponent_history.count("R")
        p_count = opponent_history.count("P")
        s_count = opponent_history.count("S")
        most_common = max(("R", r_count), ("P", p_count), ("S", s_count), key=lambda x: x[1])
        predicted = most_common[0]

    counter = {"R": "P", "P": "S", "S": "R"}
    next_move = counter[predicted]

    if random.random() < 0.05:
        next_move = random.choice(["R", "P", "S"])

    return next_move