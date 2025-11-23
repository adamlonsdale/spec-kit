from dataclasses import dataclass
from typing import List, Optional, Dict, Any

@dataclass
class Question:
    id: str
    text: str
    type: str = "text"  # text, confirm, choice

@dataclass
class ElicitationRequest:
    status: str  # "needs_input"
    context: str
    questions: List[Question]

class ElicitationRequired(Exception):
    """Exception raised when a tool needs more information."""
    def __init__(self, context: str, questions: List[Question]):
        self.request = ElicitationRequest(
            status="needs_input",
            context=context,
            questions=questions
        )
        super().__init__(context)

def create_request(context: str, questions: List[Question]) -> ElicitationRequest:
    """Helper to create an elicitation request."""
    return ElicitationRequest(
        status="needs_input",
        context=context,
        questions=questions
    )
