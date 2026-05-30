from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

from prompts.system_prompt import SYSTEM_PROMPT


class CodingAgent:

    def __init__(self):

        self.llm = ChatOllama(
            model="qwen2.5-coder:7b",
            temperature=0.2
        )

    def generate_code(self, user_prompt: str):

        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=user_prompt)
        ]

        response = self.llm.invoke(messages)

        return response.content