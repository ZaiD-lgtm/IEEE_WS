# from agent import RPSAgent
from opponent import adaptive_opponent
from single_llm import SingleLLMPlayer
from agent_2 import RPSAgent
from workflow import WorkflowPlayer
import time
rounds = 10

def get_winner(a_move, o_move):
    if a_move == o_move: return "Draw"
    rules = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}
    return "Agent" if rules[a_move] == o_move else "Opponent"

def play_single_llm(provider):
    print(f"single LLM ({provider.upper()})\n")

    player = SingleLLMPlayer(provider)
    history = []
    scores = {"Agent": 0, "Opponent": 0, "Draw": 0}
    for i in range(15):
        opponent_move = adaptive_opponent(i)
        # history.append(opponent_move)

        move = player.move(history) #llm's move
        history.append(move)
        # print(f"Round {i+1}")

        # print("-" * 25)

        winner = get_winner(move, opponent_move)
        scores[winner if winner != "Draw" else "Draw"] += 1

        print(f"ROUND {i + 1}")
        print(f"Opponent: {opponent_move}")
        print(f"LLM: {move}")
        print(f"Result: {winner}")
        print("-" * 60)
    print()
    print("---final results---")
    print(f"Agent: {scores['Agent']} | Opponent: {scores['Opponent']} | Draws: {scores['Draw']}")

def play_game(provider):
    print(f"Adaptive Agent vs. Scripted Opponent ({provider})")
    print("=" * 60)

    agent = RPSAgent(provider)
    history = []
    scores = {"Agent": 0, "Opponent": 0, "Draw": 0}

    for i in range(rounds):
        opp_move = adaptive_opponent(i)

        # decision object with reasoning
        decision = agent.move(history)
        history.append(opp_move)  # updating history after every move daecided

        winner = get_winner(decision.move, opp_move)
        scores[winner if winner != "Draw" else "Draw"] += 1

        print(f"ROUND {i + 1}")
        print(f"Analysis: {decision.analysis}")
        print(f"Prediction: {decision.prediction}")
        print(f"Action: {decision.move} vs {opp_move}")
        print(f"Result: {winner}")
        print("-" * 60)
    print()
    print("---final results---")
    print(f"Agent: {scores['Agent']} | Opponent: {scores['Opponent']} | Draws: {scores['Draw']}")

    return scores['Agent'], scores['Opponent'], scores['Draw']

def workflow(provider):
    print(f"Workflow vs. Scripted Opponent ({provider})")
    print("=" * 60)

    agent = WorkflowPlayer(provider)
    history = []
    scores = {"Agent": 0, "Opponent": 0, "Draw": 0}

    for i in range(rounds):
        opp_move = adaptive_opponent(i)

        decision = agent.move(history)

        history.append(opp_move)

        move = decision["move"]
        pattern = decision["pattern"]
        prediction = decision["prediction"]

        winner = get_winner(move, opp_move)
        scores[winner] += 1


        print(f"ROUND {i + 1}")
        print(f"Pattern: {pattern}")
        print(f"Prediction: {prediction}")
        print(f"Action: {move} vs {opp_move}")
        print(f"Result: {winner}")
        print("-" * 60)

    print("\n--- Final Results ---")
    print(f"Agent: {scores['Agent']} | Opponent: {scores['Opponent']} | Draws: {scores['Draw']}")

    return scores["Agent"], scores["Opponent"], scores["Draw"]

if __name__ == "__main__":
    # play_single_llm("mistral")
    # workflow("mistral")
    play_game("mistral")
    # score_card = [] # [[a1, o1, d1], [a2, o2, d2], [a3, o3, d3], .. ]
    # for i in range(5):
    #     agent_score, op_score, draw_score = play_game("mistral")
    #     score_card.append([agent_score, op_score, draw_score])

