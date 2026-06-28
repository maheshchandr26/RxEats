"""
graph_reasoner.py

Knowledge Graph Traversal Engine

RxEats

Author : Mahesh Chandra
"""

import networkx as nx
from graph.graph_search import GraphSearch

class GraphReasoner:

    def __init__(self, graph):

        self.graph = graph
        self.search = GraphSearch(graph)

        self.food_index = {}

        self.drug_index = {}

        self.group_index = {}

        self.nutrient_index = {}

        self.mechanism_index = {}

        self.explanation_index = {}

        self.build_indexes()

    # --------------------------------------------------

    def build_indexes(self):

        """
        Build lookup dictionaries.
        """

        for node, data in self.graph.nodes(data=True):

            node_type = data.get("type")

            if node_type == "Food":

                self.food_index[
                    data["name"].lower()
                ] = node

            elif node_type == "Drug":

                self.drug_index[
                    data["name"].lower()
                ] = node

            elif node_type == "FoodGroup":

                self.group_index[
                    data["name"]
                ] = node

            elif node_type == "Nutrient":

                self.nutrient_index[
                    data["name"]
                ] = node

            elif node_type == "Mechanism":

                self.mechanism_index[
                    data["name"]
                ] = node

            elif node_type == "Explanation":

                self.explanation_index[
                    data["explanation_id"]
                ] = node

    # --------------------------------------------------

    def find_food(self, food_name):

      result = self.search.search(

          food_name

    )

      if result is None:

          return None

      return result["node"]

    # --------------------------------------------------

    def get_food_node(self, food_name):

        node = self.find_food(food_name)

        if node is None:

            return None

        return self.graph.nodes[node]
        # --------------------------------------------------
    # Food → Nutrient
    # --------------------------------------------------

    def get_food_nutrients(

        self,

        food_name

    ):

        food_node = self.find_food(

            food_name

        )

        if food_node is None:

            return []

        nutrients = []

        for _, target, edge in self.graph.out_edges(

            food_node,

            data=True

        ):

            if edge["relation"] != "CONTAINS":

                continue

            nutrient = self.graph.nodes[target]

            nutrients.append({

                "id": target,

                "name": nutrient["name"],

                "amount": edge["amount"],

                "unit": nutrient["unit"]

            })

        return nutrients
        # --------------------------------------------------
    # Food → Food Groups
    # --------------------------------------------------

    def get_food_groups(self, food_name):

        food_node = self.find_food(food_name)

        if food_node is None:
            return []

        groups = []

        for _, target, edge in self.graph.out_edges(
            food_node,
            data=True
        ):

            if edge.get("relation") != "BELONGS_TO":
                continue

            group = self.graph.nodes[target]

            groups.append({

                "id": target,

                "group_name": group["name"],

                "description": group.get(
                    "description", ""
                ),

                "interaction_basis": group.get(
                    "interaction_basis", ""
                )

            })

        return groups
        # --------------------------------------------------
    # Food Group → Drugs
    # --------------------------------------------------

    def get_drugs_from_groups(self, food_groups, medications = None):
        if medications is None:
            medications = []

        interactions = []

        visited = set()

        for group in food_groups:

            group_node = group["id"]

            for _, drug_node, edge in self.graph.out_edges(

                group_node,

                data=True

            ):

                if edge.get("relation") != "AFFECTS":
                    continue

                drug = self.graph.nodes[drug_node]

                key = (

                    drug["drug_id"],

                    edge["interaction_id"]

                )

                if key in visited:
                    continue

                visited.add(key)

                interactions.append({

                    "drug_node": drug_node,

                    "drug_id": drug["drug_id"],

                    "drug_name": drug["name"],

                    "drug_class": drug["drug_class"],

                    "severity": edge["severity"],

                    "clinical_effect":
                        edge["clinical_effect"],

                    "recommendation":
                        edge["recommendation"],

                    "mechanism_id":
                        edge["mechanism"]

                })

        return interactions
        # --------------------------------------------------
    # Nutrient → Drugs
    # --------------------------------------------------

    def get_drugs_from_nutrients(
        self,
        nutrients, 
        medications = None
    ):
        if medications is None:
            medications = []

        interactions = []

        visited = set()

        for nutrient in nutrients:

            nutrient_node = nutrient["id"]

            for _, drug_node, edge in self.graph.out_edges(

                nutrient_node,

                data=True

            ):

                if edge.get("relation") != "AFFECTS":
                    continue

                drug = self.graph.nodes[drug_node]

                key = (

                    drug["drug_id"],

                    edge["interaction_id"]

                )

                if key in visited:
                    continue

                visited.add(key)

                mechanism_id = edge["mechanism"]

                mechanism_name = None
                clinical_explanation = None

# -----------------------------
# Find mechanism
# -----------------------------
                mechanism = self.dm.mechanisms[
                    self.dm.mechanisms["mechanism_id"] == mechanism_id
                ]

                if len(mechanism):

                    mechanism_name = mechanism.iloc[0]["mechanism_name"]

# -----------------------------
# Find explanation
# -----------------------------
                explanation = self.dm.explanations[
                    self.dm.explanations["mechanism_id"] == mechanism_id
                ]

                if len(explanation):

                    clinical_explanation = explanation.iloc[0]["explanation"]

                interactions.append({

                    "drug_node": drug_node,

                    "drug_id": drug["drug_id"],

                    "drug_name": drug["name"],

                    "drug_class": drug["drug_class"],

                    "severity": edge["severity"],

                    "clinical_effect": edge["clinical_effect"],

                    "recommendation": edge["recommendation"],

                    "mechanism": mechanism_name,

                    "clinical_explanation": clinical_explanation

                })

        return interactions
        # --------------------------------------------------
    # Drug -> Mechanism -> Explanation
    # --------------------------------------------------

    def enrich_interactions(self, interactions):

        enriched = []

        for interaction in interactions:

            mechanism = None
            explanation = None

            mechanism_node = f"MECHANISM_{interaction            ['mechanism_id']}"

            if self.graph.has_node(mechanism_node):

                mechanism = self.graph.nodes[mechanism_node]

                for _, exp_node, edge in self.graph.out_edges(
                    mechanism_node,
                    data=True
                ):

                    if edge.get("relation") == "HAS_EXPLANATION":

                        explanation = self.graph.nodes[exp_node]

                        break
            
            enriched.append({

                "drug": interaction["drug_name"],

                "drug_class": interaction["drug_class"],

                "severity": interaction["severity"],

                "clinical_effect":
                    interaction["clinical_effect"],

                "recommendation":
                    interaction["recommendation"],

                "mechanism":
                    mechanism["name"] if mechanism else None,

                "clinical_explanation":
                    explanation["text"] if explanation else None

            })

        return enriched
        # --------------------------------------------------
    # Full Graph Reasoning
    # --------------------------------------------------

    def analyze_food(self, food_name, medications = None):
        if medications is None:
            medications = []
        medications = [
            m.lower().strip()
            for m in medications
        ]
        report = {

            "food": food_name,

            "nutrients": [],

            "food_groups": [],

            "interactions": [],

            "overall_risk": "None"

        }

        nutrients = self.get_food_nutrients(

            food_name

        )

        report["nutrients"] = nutrients

        groups = self.get_food_groups(

            food_name

        )

        report["food_groups"] = groups

        interactions = []

        interactions.extend(

            self.get_drugs_from_groups(

                groups

            )

        )
        print("\nFood Groups:")
        print(groups)
        print()

        interactions.extend(

            self.get_drugs_from_nutrients(

                nutrients

            )

        )

        report["interactions"] = self.enrich_interactions(

            interactions

        )
        from patient.patient_profile import PatientProfile

        patient = PatientProfile(self.graph)
        report["interactions"] = patient.filter_interactions(

                report["interactions"],

                medications

)  

        severities = [

            x["severity"]

            for x in report["interactions"]

        ]

        if "High" in severities:

            report["overall_risk"] = "High"

        elif "Moderate" in severities:

            report["overall_risk"] = "Moderate"

        elif "Low" in severities:

            report["overall_risk"] = "Low"
        report["reasoning_path"] = self.build_reasoning_path(report)
        print("\nInteractions:")
        print(report["interactions"])
        return report
        # --------------------------------------------------
    # Explainable Reasoning Path
    # --------------------------------------------------

    def build_reasoning_path(self, report):

        paths = []

        food = report["food"]

        for interaction in report["interactions"]:

            path = []

            path.append({

                "node": food,

                "type": "Food"

            })

            for group in report["food_groups"]:

                path.append({

                    "node": group["group_name"],

                    "type": "FoodGroup"

                })

            path.append({

                "node": interaction["drug"],

                "type": "Drug"

            })

            path.append({

                "node": interaction["mechanism"],

                "type": "Mechanism"

            })

            path.append({

                "node":

                    interaction["clinical_explanation"],

                "type": "Explanation"

            })

            paths.append(path)

        return paths