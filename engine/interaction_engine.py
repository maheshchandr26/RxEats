"""
interaction_engine.py

Clinical reasoning engine for RxEats.

Author: Mahesh Chandra
"""

import pandas as pd


class InteractionEngine:

    def __init__(self, data_manager):

        self.interactions = data_manager.get_interactions()

        self.drugs = data_manager.get_drugs()

        self.mechanisms = data_manager.get_mechanisms()

        self.explanations = data_manager.get_explanations()

    # -----------------------------------------------------

    def find_interactions(self, food_groups):

        results = []

        for group in food_groups:

            group_name = group["group"]

            matches = self.interactions[
                self.interactions["trigger"] == group_name
            ]

            for _, interaction in matches.iterrows():

                drug = self.drugs[
                    self.drugs["drug_id"] ==
                    interaction["drug_id"]
                ]

                mechanism = self.mechanisms[
                    self.mechanisms["mechanism_id"] ==
                    interaction["mechanism_id"]
                ]

                explanation = self.explanations[
                    self.explanations["mechanism_id"] ==
                    interaction["mechanism_id"]
                ]

                result = {

                    "drug": None,
                    "drug_class": None,

                    "severity":
                        interaction["severity"],

                    "effect":
                        interaction["clinical_effect"],

                    "recommendation":
                        interaction["recommendation"],

                    "mechanism": None,

                    "explanation": None,

                    "trigger":
                        group_name

                }

                if len(drug):

                    result["drug"] = drug.iloc[0]["drug_name"]

                    result["drug_class"] = \
                        drug.iloc[0]["drug_class"]

                if len(mechanism):

                    result["mechanism"] = \
                        mechanism.iloc[0]["mechanism_name"]

                if len(explanation):

                    result["explanation"] = \
                        explanation.iloc[0]["explanation"]

                results.append(result)

        return results