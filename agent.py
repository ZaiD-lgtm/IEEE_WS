from typing import Literal
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from llm import get_llm

# structure of output
class AgentDecision(BaseModel):
    analysis: str = Field(description="Analyze the opponent's behavior and patterns.")
    prediction: str = Field(description="Predict what the opponent will play next.")
    move: Literal["Rock", "Paper", "Scissors"] = Field(description="Your counter-move.")


class RPSAgent:
    def __init__(self, provider="mistral"):
        self.llm = get_llm(provider)
        #structured output to get a Python object back, not a string
        self.structured_llm = self.llm.with_structured_output(AgentDecision)

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an elite Game Theory AI specializing in Rock-Paper-Scissors."),
            ("human", """
Opponent History: {history}

Task:
1. Examine the history for patterns (biases, alternating sequences, or streaks).
2. Predict the most likely next move.
3. Choose the winning counter.

Example: If they play Rock 70% of the time, play Paper.
            """)
        ])

        # Modern LCEL Chain
        self.chain = self.prompt | self.structured_llm

    def move(self, history):
        if not history:
            return AgentDecision(analysis="No history yet.", prediction="Random", move="Rock")

        # history is passsed as a string for the prompt
        return self.chain.invoke({"history": str(history)})