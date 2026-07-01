"""
graph_builder.py

RxEats Knowledge Graph Builder

Builds an in-memory biomedical Knowledge Graph
using NetworkX.

Author: Mahesh Chandra
"""

import networkx as nx
import pandas as pd

from engine.food_classifier import FoodClassifier
class KnowledgeGraphBuilder:

    def __init__(self, data_manager):

        self.dm = data_manager

        self.graph = nx.MultiDiGraph()

    # -------------------------------------------------
    # Main Build Function
    # -------------------------------------------------

    def build(self):

        print("\nBuilding RxEats Knowledge Graph...\n")

        self.add_food_nodes()

        self.add_drug_nodes()

        self.add_nutrient_nodes()

        self.add_food_group_nodes()

        self.add_compound_nodes()

        self.add_mechanism_nodes()

        self.add_explanation_nodes()

        self.build_food_group_edges()

        self.build_food_nutrient_edges()

        self.build_drug_mechanism_edges()

        self.build_mechanism_explanation_edges()

        self.build_foodgroup_drug_edges()

        self.build_nutrient_drug_edges()

        self.build_compound_food_edges()


        print("\nKnowledge Graph Complete")

        print(

            f"Nodes : {self.graph.number_of_nodes()}"

        )

        print(

            f"Edges : {self.graph.number_of_edges()}"

        )

        return self.graph

    # -------------------------------------------------
    # Food Nodes
    # -------------------------------------------------

    def add_food_nodes(self):

        foods = self.dm.foods

        for _, row in foods.iterrows():

            node = f"FOOD_{row['food_id']}"

            self.graph.add_node(

                node,

                type="Food",

                food_id=row["food_id"],

                name=row["food_name"],

                usda_id=row["usda_food_id"]

            )

    # -------------------------------------------------
    # Drug Nodes
    # -------------------------------------------------

    def add_drug_nodes(self):

        drugs = self.dm.drugs

        for _, row in drugs.iterrows():

            node = f"DRUG_{row['drug_id']}"

            self.graph.add_node(

                node,

                type="Drug",

                drug_id=row["drug_id"],

                name=row["drug_name"],

                drug_class=row["drug_class"],

                mechanism=row["mechanism"],

                primary_use=row["primary_use"]

            )

    # -------------------------------------------------
    # Nutrient Nodes
    # -------------------------------------------------

    def add_nutrient_nodes(self):

        nutrients = self.dm.nutrients

        for _, row in nutrients.iterrows():

            node = f"NUTRIENT_{row['nutrient_id']}"

            self.graph.add_node(

                node,

                type="Nutrient",

                nutrient_id=row["nutrient_id"],

                name=row["nutrient_name"],

                unit=row["unit"]

            )

    # -------------------------------------------------
    # Food Group Nodes
    # -------------------------------------------------

    def add_food_group_nodes(self):

        groups = self.dm.food_groups

        for _, row in groups.iterrows():

            node = f"GROUP_{row['group_id']}"

            self.graph.add_node(

                node,

                type="FoodGroup",

                group_id=row["group_id"],

                name=row["group_name"],

                description=row["description"],

                interaction_basis=row["interaction_basis"]

            )

    # -------------------------------------------------
    # Compound Nodes
    # -------------------------------------------------

    def add_compound_nodes(self):

        compounds = self.dm.compounds

        for _, row in compounds.iterrows():

            node = f"COMPOUND_{row['compound_id']}"

            self.graph.add_node(

                node,

                type="Compound",

                compound_id=row["compound_id"],

                name=row["compound_name"],

                category=row["category"],

                found_in=row["found_in"],

                clinical_significance=row["clinical_significance"]

            )

    # -------------------------------------------------
    # Mechanism Nodes
    # -------------------------------------------------

    def add_mechanism_nodes(self):

        mechanisms = self.dm.mechanisms

        for _, row in mechanisms.iterrows():

            node = f"MECHANISM_{row['mechanism_id']}"

            self.graph.add_node(

                node,

                type="Mechanism",

                mechanism_id=row["mechanism_id"],

                name=row["mechanism_name"],

                description=row["description"]

            )

    # -------------------------------------------------
    # Explanation Nodes
    # -------------------------------------------------

    def add_explanation_nodes(self):

        explanations = self.dm.explanations

        for _, row in explanations.iterrows():

            node = f"EXPLANATION_{row['explanation_id']}"

            self.graph.add_node(

                node,

                type="Explanation",

                explanation_id=row["explanation_id"],

                text=row["explanation"]

            )

    # -------------------------------------------------
    # Food -> Food Group
    # -------------------------------------------------


    def build_food_group_edges(self):

       print("Building Food → FoodGroup edges...")

       classifier = FoodClassifier(self.dm)

       foods = self.dm.foods

       count = 0

       group_lookup = {}

       for _, group in self.dm.food_groups.iterrows():

            group_lookup[group["group_name"]] = group["group_id"]

       for _, food in foods.iterrows():

           food_node = f"FOOD_{food['food_id']}"

           groups = classifier.classify(food)

           for g in groups:

                if g["group"] not in group_lookup:
                    continue

                group_node = f"GROUP_{group_lookup[g['group']]}"

                self.graph.add_edge(

                   food_node,

                    group_node,

                   relation="BELONGS_TO",

                   source=g["source"],

                      confidence=1.0

                  )

                count += 1

       print(f"Food Group edges created : {count}")

    # -------------------------------------------------
    # Food -> Nutrient
    # -------------------------------------------------

    def build_food_nutrient_edges(self):

        nutrient_map = {

            "protein_g": "Protein",

            "fat_g": "Total Fat",

            "carbs_g": "Carbohydrate",

            "fiber_g": "Dietary Fiber",

            "calcium_mg": "Calcium",

            "iron_mg": "Iron",

            "magnesium_mg": "Magnesium",

            "potassium_mg": "Potassium",

            "sodium_mg": "Sodium",

            "vitamin_c_mg": "Vitamin C",

            "vitamin_k_ug": "Vitamin K"

        }

        foods = self.dm.foods

        nutrients = self.dm.nutrients

        nutrient_lookup = {}

        for _, n in nutrients.iterrows():

            nutrient_lookup[
                n["nutrient_name"]
            ] = n

        for _, food in foods.iterrows():

            food_node = f"FOOD_{food['food_id']}"

            for column, nutrient_name in nutrient_map.items():

                if column not in foods.columns:
                    continue

                value = food[column]

                if pd.isna(value):
                    continue

                if nutrient_name not in nutrient_lookup:
                    continue

                nutrient = nutrient_lookup[nutrient_name]

                nutrient_node = f"NUTRIENT_{nutrient['nutrient_id']}"

                self.graph.add_edge(

                    food_node,

                    nutrient_node,

                    relation="CONTAINS",

                    amount=float(value),

                    unit=nutrient["unit"],

                    source="USDA FoodData Central",

                    confidence=1.0

                )
        # -------------------------------------------------
    # Drug -> Mechanism
    # -------------------------------------------------

    def build_drug_mechanism_edges(self):

        drugs = self.dm.drugs

        mechanism_lookup = {}

        for _, row in self.dm.mechanisms.iterrows():

            mechanism_lookup[
                row["mechanism_name"].lower()
            ] = row["mechanism_id"]

        for _, drug in drugs.iterrows():

            name = str(drug["mechanism"]).lower()

            if name not in mechanism_lookup:
                continue

            drug_node = f"DRUG_{drug['drug_id']}"

            mechanism_node = \
                f"MECHANISM_{mechanism_lookup[name]}"

            self.graph.add_edge(

                drug_node,

                mechanism_node,

                relation="HAS_MECHANISM",

                source="Drug Mechanism Knowledge Base",

                confidence=0.98

            )

    # -------------------------------------------------
    # Mechanism -> Explanation
    # -------------------------------------------------

    def build_mechanism_explanation_edges(self):

        explanations = self.dm.explanations

        for _, row in explanations.iterrows():

            mechanism_node = f"MECHANISM_{row    ['mechanism_id']}"
            explanation_node = f"EXPLANATION_{row    ['explanation_id']}"

        # Create explanation node
            self.graph.add_node(

                explanation_node,

                explanation_id=row["explanation_id"],

                text=row["explanation"],

                type="Explanation"

            )

        # Connect mechanism -> explanation
            self.graph.add_edge(

                mechanism_node,

                explanation_node,

                relation="HAS_EXPLANATION",

                source="Clinical Explanation Library",

                confidence=1.0

            )
        # -------------------------------------------------
    # Food Group -> Drug
    # -------------------------------------------------

    def build_foodgroup_drug_edges(self):

        interactions = self.dm.interactions

        for _, row in interactions.iterrows():

            trigger_type = (
                str(row["trigger_type"])
                .strip()
                .lower()
                .replace(" ", "_")
            )

            if trigger_type != "food_group":
                continue

            group = self.dm.food_groups[

                self.dm.food_groups["group_name"]

                == row["trigger"]

            ]

            if len(group) == 0:
                continue

            group_node = \
                f"GROUP_{group.iloc[0]['group_id']}"

            drug_node = f"DRUG_{row['drug_id']}"

            self.graph.add_edge(

                group_node,

                drug_node,

                relation="AFFECTS",

                interaction_id=row["interaction_id"],

                severity=row["severity"],

                evidence=row["evidence"],

                clinical_effect=row["clinical_effect"],

                recommendation=row["recommendation"],

                mechanism=row["mechanism_id"],

                source="RxEats Clinical Knowledge Base",

                confidence=0.97

            )
        # -------------------------------------------------
    # Nutrient -> Drug
    # -------------------------------------------------

    def build_nutrient_drug_edges(self):

        print("\nBuilding Nutrient → Drug edges...")

        interactions = self.dm.interactions

        nutrient_lookup = {}

    # -----------------------------
    # Build lookup table
    # -----------------------------

        for _, row in self.dm.nutrients.iterrows():

            nutrient_lookup[
                str(row["nutrient_name"]).strip().lower    ()
            ] = row["nutrient_id"]

        count = 0

    # -----------------------------
    # Build edges
    # -----------------------------

        for _, row in interactions.iterrows():

            trigger_type = (
                str(row["trigger_type"])
                .strip()
                .lower()
            )

            if trigger_type != "nutrient":
                continue

            trigger = (
                str(row["trigger"])
                .strip()
                .lower()
            )

            if trigger not in nutrient_lookup:

                print(
                    "❌ Nutrient not found:",
                    repr(trigger)
                )

                continue

            nutrient_node = (
                f"NUTRIENT_{nutrient_lookup[trigger]}"
            )

            drug_node = (
                f"DRUG_{row['drug_id']}"
            )

            self.graph.add_edge(

                nutrient_node,

               drug_node,

               relation="AFFECTS",

               interaction_id=row["interaction_id"],

              severity=row["severity"],

               evidence=row["evidence"],

               clinical_effect=row["clinical_effect"],

               recommendation=row["recommendation"],

               mechanism=row["mechanism_id"],

              source="Clinical Pharmacology Database",

              confidence=0.99

            )

            count += 1

            print(
                f"✅ {trigger} -> {drug_node}"
            )

        print(
            f"\nTotal Nutrient→Drug edges created :     {count}"
        )

    # -----------------------------
    # Verify Potassium node
    # -----------------------------

        potassium = nutrient_lookup.get("potassium")

        if potassium is not None:

         potassium_node = f"NUTRIENT_{potassium}"

         print("\n========== POTASSIUM EDGES ==========")

         total = 0

        for _, target, edge in self.graph.out_edges(
                potassium_node,
                data=True
            ):

               if edge.get("relation") != "AFFECTS":
                   continue

               total += 1

               print(
                    target,
                 self.graph.nodes[target]["name"]
                )

        print(
                "Total Potassium Drug Edges:",
                total
            )
        # -------------------------------------------------
    # Compound -> Food
    # -------------------------------------------------

    def build_compound_food_edges(self):

        foods = self.dm.foods

        compounds = self.dm.compounds

        for _, compound in compounds.iterrows():

            keyword = str(

                compound["found_in"]

            ).lower()

            for _, food in foods.iterrows():

                if keyword in str(

                    food["food_name"]

                ).lower():

                    compound_node = \
                        f"COMPOUND_{compound['compound_id']}"
                    food_node = \
                        f"FOOD_{food['food_id']}"

                    self.graph.add_edge(

                        compound_node,

                        food_node,

                        relation="FOUND_IN"

                    )
    def build_explanation_nodes(self):

        explanations = self.dm.explanations

        for _, row in explanations.iterrows():

            node = f"EXPLANATION_{row['explanation_id']}"

            self.graph.add_node(

                node,

                type="Explanation",

                explanation=row["explanation"]

            )