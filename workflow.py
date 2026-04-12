from llm import get_llm
import random


class WorkflowPlayer:
    def __init__(self, provider="mistral"):
        self.llm = get_llm(provider)

    def detect_pattern(self, history):
        #llm to analyse pattern but this is stateless-- no memory across rounds except the history passed in prompt
        prompt = f"""
Analyze this Rock-Paper-Scissors history:
{history}

Find:
- Most frequent move
- Any pattern (alternating, repeating, streak)

Respond in 1-2 lines.
"""

        response = self.llm.invoke(prompt)
        return response.content.strip()


    def predict_move(self, history):
    #llm to predict next move but each call is independent
        prompt = f"""
Given this history:
{history}

Predict the opponent's next move.

Respond ONLY with:
Rock, Paper, or Scissors
"""

        response = self.llm.invoke(prompt)
        return response.content.strip()

    ##aggregator fn to choose move -- key part of workflow
    def choose_move(self, pattern, prediction, history):
        ## aggregator fn can be anything-- we intentionally introduce a flaw ie over reliance on recent moves so that initally it is smart but with enough rounds and pattern changes it fails
        counter = {
            "Rock": "Paper",
            "Paper": "Scissors",
            "Scissors": "Rock"
        }

        #short term bias
        if len(history) >= 3:
            recent = history[-3:]

            if recent.count("Rock") >= 2:
                return "Paper"

            elif recent.count("Paper") >= 2:
                return "Scissors"

            elif recent.count("Scissors") >= 2:
                return "Rock"

        if prediction in counter:
            return counter[prediction]


        pattern = pattern.lower()

        if "rock" in pattern:
            return "Paper"
        elif "paper" in pattern:
            return "Scissors"
        elif "scissors" in pattern:
            return "Rock"

        #add little randomness for beginning rounds
        if random.random() < 0.2:
            return random.choice(["Rock", "Paper", "Scissors"])

        return "Rock"

    def move(self, history):
        """
        workflow:
        history → pattern → prediction → aggregation → move
        No memory.
        No learning.
        """

        if not history:
            return {
                "pattern": "No history",
                "prediction": "Random",
                "move": "Rock"
            }

        pattern = self.detect_pattern(history)

        prediction = self.predict_move(history)

        move = self.choose_move(pattern, prediction, history)

        return {
            "pattern": pattern,
            "prediction": prediction,
            "move": move
        }