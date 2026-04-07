import random

#opp1
def adaptive_opponent(round_num):
    # random for first few
    if round_num < 5:
        return random.choice(["Rock", "Paper", "Scissors"])

    # leave a bias
    elif round_num < 10:
        return "Rock" if random.random() < 0.7 else random.choice(["Paper", "Scissors"])

    # giving away pattern
    else:
        pattern = ["Rock", "Paper"]
        return pattern[round_num % 2]