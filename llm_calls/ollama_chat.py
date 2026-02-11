from ollama import chat
from test_cases.test_case_formatter import TestCasesPayload


class Conversations:

    @staticmethod
    def get_answer(model, messages, format):
        response = chat(model, messages, format=format)
        return response.message.content
    