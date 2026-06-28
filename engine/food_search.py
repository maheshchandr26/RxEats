"""
food_search.py

Fuzzy food search engine.
"""

from rapidfuzz import process


class FoodSearch:

    def __init__(self, data_manager):

        self.foods = data_manager.get_foods()

        self.food_names = self.foods["food_name"].tolist()

    # --------------------------------------------------

    def search(self, query):

        match = process.extractOne(
            query,
            self.food_names
        )

        if match is None:
            return None

        food_name = match[0]

        result = self.foods[
            self.foods["food_name"] == food_name
        ]

        if result.empty:
            return None

        return result.iloc[0]