# agent.py
from typing import Literal
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
# from langchain.memory import ConversationBufferMemory
from llm import get_llm

# structure of output
class AgentDecision(BaseModel):
    analysis: str = Field(description="Pattern analysis of opponent")
    prediction: str = Field(description="Predicted next move")
    move: Literal["Rock", "Paper", "Scissors"]

class RPSAgent:
    def __init__(self, provider="mistral"):
        self.llm = get_llm(provider)

        #structured output to get a Python object back, not a string
        self.decision_llm = self.llm.with_structured_output(AgentDecision)

        #internal state
        self.strategy_memory = {
            "last_analysis": None,
            "confidence": 0.0
        }

        ## history -> analysis -> decision
        #analysis
        self.analysis_prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a pattern recognition expert."),
            ("human", """
Opponent History: {history}

Analyze:
- Any bias (e.g., frequent Rock)
- Any pattern (alternating, streaks)
- Any change in behavior

Be concise but clear.
""")
        ])

        #decision
        self.decision_prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a strategic game-playing AI."),
            ("human", """
Analysis: {analysis}

Based on this:
1. Predict opponent's next move
2. Choose the best counter

Return structured output.
""")
        ])


        #LCEL Chains- LangChain Expression Language
        self.analysis_chain = self.analysis_prompt | self.llm
        self.decision_chain = self.decision_prompt | self.decision_llm

    def move(self, history):
        if not history:
            return AgentDecision(
                analysis="No history yet",
                prediction="Random",
                move="Rock"
            )

        ###
        analysis_response = self.analysis_chain.invoke({
            "history": str(history)
        })

        analysis_text = analysis_response.content


        self.strategy_memory["last_analysis"] = analysis_text

        #confidence heuristic
        if "pattern" in analysis_text.lower() or "bias" in analysis_text.lower():
            self.strategy_memory["confidence"] += 0.1

        ###
        decision = self.decision_chain.invoke({
            "analysis": analysis_text
        })

        return decision