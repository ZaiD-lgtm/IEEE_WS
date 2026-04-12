'''
from langchain.chains import LLMChain

self.analysis_chain = LLMChain(
    prompt=self.analysis_prompt,
    llm=self.llm
)

self.decision_chain = LLMChain(
    prompt=self.decision_prompt,
    llm=self.decision_llm
)
'''