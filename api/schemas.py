"""
schemas.py

Pydantic models for API requests and responses.
"""

from pydantic import BaseModel
from typing import List

class AnalyzeRequest(BaseModel):

    food: str

    medications: List[str] = []

    diseases: List[str] = []

    age: int = 0

    gender: str = ""


class AnalyzeResponse(BaseModel):

    food: str

    overall_risk: str

    summary: str

    food_groups: list

    nutrients: list

    interactions: list

    recommendations: list