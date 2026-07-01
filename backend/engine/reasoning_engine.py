"""
reasoning_engine.py

RxEats Knowledge Graph Reasoning Engine

Author: Mahesh Chandra
"""

from graph.graph_builder import KnowledgeGraphBuilder
from graph.graph_reasoner import GraphReasoner
from graph.graph_visualizer import GraphVisualizer
from graph.graph_search import GraphSearch

class ReasoningEngine:

    def __init__(self, data_manager):

        print("\n===================================")
        print("Initializing RxEats Knowledge Graph")
        print("===================================\n")

        self.data_manager = data_manager

        # ----------------------------------------
        # Build Knowledge Graph
        # ----------------------------------------

        builder = KnowledgeGraphBuilder(
            self.data_manager
        )

        self.graph = builder.build()

        # ----------------------------------------
        # Initialize Graph Reasoner
        # ----------------------------------------

        self.reasoner = GraphReasoner(
            self.graph,
            self.data_manager
        )

        # ----------------------------------------
        # Initialize Graph Visualizer
        # ----------------------------------------

        self.visualizer = GraphVisualizer(
            self.graph
        )

        print("\n===================================")
        print("Knowledge Graph Ready")
        print("===================================\n")

        print(f"Nodes : {self.graph.number_of_nodes()}")
        print(f"Edges : {self.graph.number_of_edges()}")

        print()

    # --------------------------------------------------------
    # Main Analysis
    # --------------------------------------------------------

    def analyze(self, food_name, medications = None):
        if medications is None:
            medications = []

        print("\n===================================")
        print(f"Analyzing : {food_name}")
        print("===================================\n")

        # -----------------------------
        # Graph Reasoning
        # -----------------------------

        report = self.reasoner.analyze_food(
            food_name,
            medications
        )

        # Food not found
        if report is None:

            return {

                "error": "Food not found."

            }

        # -----------------------------
        # Build Visualization Graph
        # -----------------------------

        visual_graph = self.visualizer.build_visual_graph(
            report
        )

        graph_json = self.visualizer.export_json(
            visual_graph
        )

        report["knowledge_graph"] = graph_json

        return report

    # --------------------------------------------------------
    # Graph Access
    # --------------------------------------------------------

    def get_graph(self):

        return self.graph

    # --------------------------------------------------------
    # Statistics
    # --------------------------------------------------------

    def graph_statistics(self):

        return {

            "nodes": self.graph.number_of_nodes(),

            "edges": self.graph.number_of_edges(),

            "foods": len(self.reasoner.food_index),

            "drugs": len(self.reasoner.drug_index),

            "nutrients": len(self.reasoner.nutrient_index),

            "food_groups": len(self.reasoner.group_index),

            "mechanisms": len(self.reasoner.mechanism_index)

        }

    # --------------------------------------------------------
    # Search Food
    # --------------------------------------------------------

    def search_food(self, query):

        return self.reasoner.search.search(query)

    # --------------------------------------------------------
    # Graph Export
    # --------------------------------------------------------

    def export_graph(self):

        return self.visualizer.export_json(
            self.graph
        )