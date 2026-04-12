import random
from single_llm import SingleLLMPlayer
#opp1
def adaptive_opponent(round_num):
    # random for first few
    if round_num < 3:
        return random.choice(["Rock", "Paper", "Scissors"])

    # leave a bias
    elif round_num < 7:
        return "Rock" if random.random() < 0.7 else random.choice(["Paper", "Scissors"])

    # giving away pattern
    else:
        pattern = ["Rock", "Paper"]
        return pattern[round_num % 2]

# def adaptive_opponent(round_num):
#     pattern = ["Rock", "Paper"]
#     return pattern[round_num % 2]

def single_llm(provider : str):
    agent = SingleLLMPlayer(provider)
    return agent.move("")

if __name__ == "__main__":
    for i in range(5):
        move = single_llm("mistral")
        print(move)