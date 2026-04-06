from pydantic import BaseModel
from typing import List, Optional

class Email(BaseModel):
    id: str
    sender: str
    subject: str
    body: str
    priority: Optional[str] = "normal"

class Observation(BaseModel):
    inbox: List[Email]
    tasks_completed: int

class Action(BaseModel):
    action_type: str
    email_id: str
    content: Optional[str] = None

class Reward(BaseModel):
    score: float
    feedback: str
