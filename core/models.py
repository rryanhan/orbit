from pydantic import BaseModel, Field
from datetime import date
from typing import Dict, List, Optional

# Represents user-defined scheduling preferences
class Knobs(BaseModel):
    morning_bias: float = Field(0.0, description="Bias toward morning scheduling (-1 to +1).")
    avoid_evenings: bool = Field(False, description="Avoid scheduling after 8PM.")
    max_daily_blocks: int = Field(2, description="Max focused blocks per day.")
    chunk_minutes: int = Field(50, description="Length of each focus block in minutes.")

# Represents a task to be scheduld
class Task(BaseModel):
    id: str
    title: str
    due_date: Optional[date]
    est_minutes: int
    priority: int

# Represents a daily plan consisting of scheduled tasks
class Plan(BaseModel):
    by_day: Dict[str, List[Dict]]

# Represents reflection output from the LLM with adjusted knobs
class Reflection(BaseModel):
    summary: str
    insights: Dict
    knobs: Knobs
