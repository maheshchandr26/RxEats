"""
graph_visualizer.py

RxEats Graph Visualizer

Creates a visualization subgraph that can
be rendered in React Flow / Cytoscape.

Author : Mahesh Chandra
"""

import networkx as nx


class GraphVisualizer:

    def __init__(self, graph):

        self.graph = graph

    # ----------------------------------------------------

    def build_visual_graph(self, report):

        """
        Build visualization graph from analysis report.
        """

        visual = nx.MultiDiGraph()

        food = report["food"]

        food_node = f"FOOD::{food}"

        visual.add_node(

            food_node,

            id=food_node,

            label=food,

            type="Food"

        )

        # ---------------------------------------------
        # Food Groups
        # ---------------------------------------------

        for group in report["food_groups"]:

            group_node = f"GROUP::{group['group_name']}"

            visual.add_node(

                group_node,

                id=group_node,

                label=group["group_name"],

                type="FoodGroup"

            )

            visual.add_edge(

                food_node,

                group_node,

                relation="BELONGS_TO"

            )

        # ---------------------------------------------
        # Nutrients
        # ---------------------------------------------

        for nutrient in report["nutrients"]:

            nutrient_node = f"NUTRIENT::{nutrient['name']}"

            visual.add_node(

                nutrient_node,

                id=nutrient_node,

                label=nutrient["name"],

                type="Nutrient",

                value=nutrient["amount"]

            )

            visual.add_edge(

                food_node,

                nutrient_node,

                relation="CONTAINS"

            )

        # ---------------------------------------------
        # Drugs
        # ---------------------------------------------

        for interaction in report["interactions"]:

            drug_node = f"DRUG::{interaction['drug']}"

            visual.add_node(

                drug_node,

                id=drug_node,

                label=interaction["drug"],

                type="Drug"

            )

            mechanism_node = None

            if interaction["mechanism"]:

                mechanism_node = (

                    f"MECHANISM::{interaction['mechanism']}"

                )

                visual.add_node(

                    mechanism_node,

                    id=mechanism_node,

                    label=interaction["mechanism"],

                    type="Mechanism"

                )

            explanation_node = None

            if interaction["clinical_explanation"]:

                explanation_node = (

                    f"EXPLANATION::{interaction['drug']}"

                )

                visual.add_node(

                    explanation_node,

                    id=explanation_node,

                    label="Explanation",

                    text=interaction["clinical_explanation"],

                    type="Explanation"

                )

            # ----------------------------------------
            # Food Groups → Drug
            # ----------------------------------------

            for group in report["food_groups"]:

                group_node = (

                    f"GROUP::{group['group_name']}"

                )

                visual.add_edge(

                    group_node,

                    drug_node,

                    relation="AFFECTS"

                )

            # ----------------------------------------
            # Drug → Mechanism
            # ----------------------------------------

            if mechanism_node:

                visual.add_edge(

                    drug_node,

                    mechanism_node,

                    relation="HAS_MECHANISM"

                )

            # ----------------------------------------
            # Mechanism → Explanation
            # ----------------------------------------

            if mechanism_node and explanation_node:

                visual.add_edge(

                    mechanism_node,

                    explanation_node,

                    relation="HAS_EXPLANATION"

                )

        return visual

    # ----------------------------------------------------

    def export_json(self, graph):

        """
        Export graph to React.
        """

        nodes = []

        edges = []

        for node, data in graph.nodes(data=True):

            nodes.append({

                "id": node,

                "label": data.get(

                    "label",

                    node

                ),

                "type": data.get(

                    "type",

                    "Default"

                ),

                "data": data

            })

        edge_id = 0

        for u, v, data in graph.edges(data=True):

            edge_id += 1

            edges.append({

                "id": str(edge_id),

                "source": u,

                "target": v,

                "label": data["relation"]

            })

        return {

            "nodes": nodes,

            "edges": edges

        }