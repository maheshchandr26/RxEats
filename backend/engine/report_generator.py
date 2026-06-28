"""
report_generator.py

Generates a structured clinical report
from reasoning engine output.

Author: Mahesh Chandra
"""

from datetime import datetime
import pandas as pd

class ReportGenerator:

    def __init__(self):
        pass

    # ----------------------------------------------------

    def generate(self, report):

        final_report = {

            "generated_at":
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

            "food":
                report["food"],

            "overall_risk":
                report["overall_risk"],

            "summary":
                self.generate_summary(report),

            "food_groups":
                self.format_food_groups(report),
        
            "nutrients":
                self.format_nutrients(report),

            "interactions":
                self.format_interactions(report),

            "recommendations":
                self.generate_recommendations(report),

    # ----------------------------
    # Knowledge Graph
    # ----------------------------

            "knowledge_graph":
                report.get("knowledge_graph", {}),

    # ----------------------------
    # Explainable AI
    # ----------------------------

            "reasoning_path":
                report.get("reasoning_path", [])

}
        import math

        def clean(obj):

          if isinstance(obj, dict):
            return {k: clean(v) for k, v in obj.items()}

          if isinstance(obj, list):
            return [clean(v) for v in obj]

          if pd.isna(obj):
           return None

          return obj

        final_report = clean(final_report)

        return final_report

    # ----------------------------------------------------

    def generate_summary(self, report):

        n = len(report["interactions"])

        if n == 0:

            return (
                "No clinically significant food-drug "
                "interactions were detected."
            )

        kg = report.get("knowledge_graph", {})

        nodes = len(kg.get("nodes", []))

        edges = len(kg.get("edges", []))

        return (

            f"{report['food']} belongs to "

            f"{len(report['food_groups'])} clinical food groups "

            f"and may cause {n} potential "
        
            f"drug interaction(s). "

            f"The explanation graph contains "

            f"{nodes} nodes and {edges} relationships."

)

    # ----------------------------------------------------

    def format_food_groups(self, report):

       groups = []

       for g in report.get("food_groups", []):

           groups.append({

               "group":
                   g.get("group")
                   or g.get("group_name")
                   or g.get("label"),

               "identified_by":
                   g.get("source", "Knowledge Graph"),

               "description":
                   g.get("description"),

               "interaction_basis":
                   g.get("interaction_basis")

        })

       return groups

    # ----------------------------------------------------

    def format_nutrients(self, report):

        nutrients = []

        data = report.get("nutrients", [])

    # -----------------------------
    # New Graph format (list)
    # -----------------------------
        if isinstance(data, list):

            for nutrient in data:

                value = nutrient.get("amount")

                if pd.isna(value):
                    value = None

                nutrients.append({

                    "name": nutrient.get("name"),

                    "value": value

                })

            return nutrients

    # -----------------------------
    # Old format (dict)
    # -----------------------------
        if isinstance(data, dict):

            for nutrient, value in data.items():

               if pd.isna(value):
                  value = None

               nutrients.append({

                 "name": nutrient,

                 "value": value

            })

        return nutrients

    # ----------------------------------------------------

    def format_interactions(self, report):

       interactions = []

       for interaction in report["interactions"]:

           interactions.append({

               "drug":
                   interaction.get("drug"),

               "drug_class":
                   interaction.get("drug_class"),
   
               "severity":
                   interaction.get("severity"),

               "mechanism":
                   interaction.get("mechanism"),
   
            # NEW NAME
               "effect":
                   interaction.get("clinical_effect"),

               "recommendation":
                   interaction.get("recommendation"),

            # NEW NAME
               "clinical_explanation":
                   interaction.get("clinical_explanation")

           })

       return interactions

    # ----------------------------------------------------

    def generate_recommendations(self, report):

        recommendations = []

        for interaction in report["interactions"]:

            recommendation = interaction["recommendation"]

            if recommendation not in recommendations:

                recommendations.append(recommendation)

        return recommendations
        # ----------------------------------------------------
    # Graph Summary
    # ----------------------------------------------------

    def graph_statistics(self, report):

        kg = report.get("knowledge_graph", {})

        return {

            "nodes":
                len(kg.get("nodes", [])),

            "edges":
                len(kg.get("edges", []))

        }