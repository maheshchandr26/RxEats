"""
path_explainer.py

Explainable Graph Traversal

RxEats Knowledge Graph

Author : Mahesh Chandra
"""

import networkx as nx


class PathExplainer:

    def __init__(self, graph):

        self.graph = graph

    # -----------------------------------------------------

    def explain_path(self, start_node, end_node):

        try:

            path = nx.shortest_path(

                self.graph,

                start_node,

                end_node

            )

        except nx.NetworkXNoPath:

            return None

        explanation = []

        for i in range(len(path) - 1):

            source = path[i]

            target = path[i + 1]

            edge = self.graph.get_edge_data(

                source,

                target

            )

            edge = list(edge.values())[0]

            explanation.append({

                "source": self.graph.nodes[source]["name"],

                "relation": edge["relation"],

                "target": self.graph.nodes[target]["name"]

            })

        return explanation

    # -----------------------------------------------------

    def print_path(self, explanation):

        if explanation is None:

            print("No Path")

            return

        print("\nClinical Reasoning Path\n")

        for step in explanation:

            print(

                f"{step['source']}"

            )

            print("   |")

            print(

                f" {step['relation']}"

            )

            print("   |")

            print(

                f"{step['target']}"

            )

            print()