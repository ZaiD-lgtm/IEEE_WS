from llm import get_llm

class SingleLLMPlayer:
    def __init__(self, provider="gemini"):
        self.llm = get_llm(provider)

    #stateless llm call-- no knowledge of past
    def move(self, history):
        prompt = f"""
You are playing Rock-Paper-Scissors.

Opponent move history:
{history}

Try to:
1. Guess the opponent's next move
2. Choose the best counter

Respond with ONLY:
Rock or Paper or Scissors
"""

        response = self.llm.invoke(prompt)

        # Different models return slightly different formats
        try:
            return response.content.strip()
        except:
            return str(response).strip()