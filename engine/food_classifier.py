"""
food_classifier.py

Hybrid Food Classification Engine

Author: Mahesh Chandra
"""

import pandas as pd


class FoodClassifier:

    def __init__(self, data_manager):

        self.thresholds = data_manager.get_food_thresholds()
        self.mapping = data_manager.get_food_group_mapping()

    # ------------------------------------------------

    def classify(self, food):

        groups = []

        groups.extend(
            self.classify_by_threshold(food)
        )

        groups.extend(
            self.classify_by_mapping(food)
        )

        # Remove duplicates
        unique = {}

        for g in groups:
            unique[g["group"]] = g

        return list(unique.values())

    # ------------------------------------------------
    # Threshold Classification
    # ------------------------------------------------

    def classify_by_threshold(self, food):

        results = []

        nutrient_map = {

            "Energy": "energy_kcal",
            "Protein": "protein_g",
            "Total Fat": "fat_g",
            "Carbohydrate": "carbs_g",
            "Dietary Fiber": "fiber_g",
            "Sugars": "sugar_g",
            "Calcium": "calcium_mg",
            "Iron": "iron_mg",
            "Magnesium": "magnesium_mg",
            "Phosphorus": "phosphorus_mg",
            "Potassium": "potassium_mg",
            "Sodium": "sodium_mg",
            "Vitamin K": "vitamin_k_ug",
            "Vitamin C": "vitamin_c_mg",
            "Cholesterol": "cholesterol_mg"
        }

        for _, rule in self.thresholds.iterrows():

            nutrient = rule["nutrient_name"]

            column = nutrient_map.get(nutrient)

            if column is None:
                continue

            if column not in food.index:
                continue

            value = food[column]

            if pd.isna(value):
                continue

            threshold = rule["threshold"]

            operator = rule["operator"]

            matched = False

            if operator == ">=":
                matched = value >= threshold

            elif operator == ">":
                matched = value > threshold

            elif operator == "<=":
                matched = value <= threshold

            elif operator == "<":
                matched = value < threshold

            elif operator == "==":
                matched = value == threshold

            if matched:

                results.append({

                    "group": rule["assigns_group"],
                    "source": "Threshold",
                    "nutrient": nutrient,
                    "value": value

                })

        return results

    # ------------------------------------------------
    # Manual Mapping
    # ------------------------------------------------

    def classify_by_mapping(self, food):

        results = []

        food_name = str(
            food["food_name"]
        ).lower()

        matches = self.mapping[
            self.mapping["food_name"]
            .str.lower() == food_name
        ]

        for _, row in matches.iterrows():

            results.append({

                "group": row["group_name"],
                "source": "Mapping",
                "nutrient": None,
                "value": None

            })

        return results