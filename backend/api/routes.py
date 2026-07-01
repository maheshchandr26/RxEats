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

@router.get("/foods")
def get_foods():
    return sorted(reasoner.graph_search.food_names)
@router.get("/drugs")
def get_drugs():
    return sorted(
        reasoner.dm.drugs["drug_name"].tolist()
    )
@router.get("/search_food")
def search_food(q: str):
    return reasoner.graph_search.search_contains(q)