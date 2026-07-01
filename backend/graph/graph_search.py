"""
graph_search.py

Knowledge Graph Search Engine

Searches directly over Food nodes
inside the Knowledge Graph.

Author : Mahesh Chandra
"""

from rapidfuzz import process


class GraphSearch:

    def __init__(self, graph):

        self.graph = graph

        self.food_lookup = {}

        self.food_names = []

        self.build_index()

    # --------------------------------------------------

    def build_index(self):

        """
        Build searchable food index.
        """

        for node, data in self.graph.nodes(data=True):

            if data.get("type") != "Food":
                continue

            name = data["name"]

            self.food_lookup[name] = node

            self.food_names.append(name)

        print(f"Indexed {len(self.food_names)} foods.")

    # --------------------------------------------------

    def search(self, query):

        query = query.lower().strip()

        result = process.extractOne(
            query,
            self.food_names,
            processor=str.lower,
            score_cutoff=60
        )

        if result is None:
            return None

        food_name = result[0]

        node = self.food_lookup[food_name]

        return {
            "node": node,
            "food_name": food_name,
            "score": result[1]
        }

    # --------------------------------------------------

    def get_node(self, food_name):

        return self.food_lookup.get(food_name)

    # --------------------------------------------------

    def search_by_prefix(self, prefix):

        prefix = prefix.lower()

        results = []

        for food in self.food_names:

            if food.lower().startswith(prefix):

                results.append(food)

        return sorted(results)

    # --------------------------------------------------

    def search_contains(self, text):

        text = text.lower()

        results = []

        for food in self.food_names:

            if text in food.lower():

                results.append(food)

        return sorted(results)

    # --------------------------------------------------

    def total_foods(self):

        return len(self.food_names)