from pydantic import BaseModel
from typing import List, Optional

class Step(BaseModel):
    stepNumber: int
    action: Optional[str] = None

class TestCase(BaseModel):
    testCaseID: int
    title: str
    description: str
    steps: List[Step]
    expectedResult: Optional[str] = None
    actualResult: Optional[str] = None
    notes: Optional[str] = None

class TestCasesPayload(BaseModel):
    testCases: List[TestCase]

class Payload:

    @staticmethod
    def get_format():
        return TestCasesPayload.model_json_schema()