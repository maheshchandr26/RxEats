"""
routes.py

RxEats API routes.
"""

from fastapi import APIRouter
from fastapi.encoders import jsonable_encoder
from engine.data_manager import DataManager
from engine.reasoning_engine import ReasoningEngine
from engine.report_generator import ReportGenerator

from api.schemas import AnalyzeRequest


router = APIRouter()


# ---------------------------------------------

dm = DataManager()

reasoner = ReasoningEngine(dm)

generator = ReportGenerator()

# ---------------------------------------------


@router.post("/analyze")
def analyze(request: AnalyzeRequest):

    report = reasoner.analyze(
      food_name=request.food,
      medications=request.medications
)

    report = generator.generate(report)

    return jsonable_encoder(report)