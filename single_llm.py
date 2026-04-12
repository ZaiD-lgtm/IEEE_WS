from llm import get_llm

class SingleLLMPlayer:
    def __init__(self, provider="gemini"):
        self.llm = get_llm(provider)

    #stateless llm call -- no knowledge of past and no context across rounds
    def move(self, history):
        prompt = f"""
You are playing Rock-Paper-Scissors.

move history played by you:
{history}

Respond with ONLY:
Rock or Paper or Scissors
"""
#         prompt = f"""
#         You are playing Rock-Paper-Scissors.
#
#         Respond with ONLY:
#         Rock or Paper or Scissors
#         try not to pick rock everytime
#         """
        response = self.llm.invoke(prompt)

        # Different models return slightly different formats
        try:
            return response.content.strip()
        except:
            return str(response).strip()