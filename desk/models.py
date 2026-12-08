from typing import Literal

from pydantic import BaseModel, Field

class Complaint(BaseModel):
    complaint_id: str = Field(pattern=r"^C\d{3}$")
    customer_id: str = Field(pattern=r"^SB\d{4}$")
    channel: Literal["app", "branch", "email","phone"]
    text: str = Field(min_length=10)

class Triage(BaseModel):
    category: Literal["Card","Loan","Account","Digital"]
    urgency: Literal["low","medium","high"]
    reason: str = Field(min_length=3, max_length=200)