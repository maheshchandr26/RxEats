from engine.data_manager import DataManager
from engine.reasoning_engine import ReasoningEngine

dm = DataManager()
reasoner = ReasoningEngine(dm)

report = reasoner.analyze(
    "Spinach",
    ["Warfarin", "Metformin"]
)

from pprint import pprint
pprint(report)

group = report["food_groups"][0]["id"]

print("\n====== GROUP EDGES ======\n")

for _, target, edge in reasoner.graph.out_edges(group, data=True):
    print(target, edge)
potassium = None

for node, data in reasoner.graph.nodes(data=True):
    if data.get("type") == "Nutrient" and data.get("name") == "Potassium":
        potassium = node
        break

print("Potassium node:", potassium)

for _, target, edge in reasoner.graph.out_edges(potassium, data=True):
    print(target, edge)