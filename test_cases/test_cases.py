from helper import PayloadData
from .test_case_formatter import Payload
from llm_calls.ollama_chat import Conversations


class TestCases:

    @staticmethod
    def create_test_cases():

        format = Payload.get_format()
        result = Conversations.get_answer(PayloadData.model, PayloadData.messages, format)
        return result