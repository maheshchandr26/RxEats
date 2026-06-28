"""
patient_profile.py

Patient Graph Builder

Creates a temporary Patient node inside
the Knowledge Graph for personalized
drug-food interaction reasoning.

Author : Mahesh Chandra
"""

import uuid


class PatientProfile:

    def __init__(self, graph):

        self.graph = graph

    # --------------------------------------------------
    # Create Patient
    # --------------------------------------------------

    def create_patient(

        self,

        patient_name,

        age,

        gender,

        medications,

        diseases=None,

        allergies=None

    ):

        if diseases is None:
            diseases = []

        if allergies is None:
            allergies = []

        patient_node = f"PATIENT_{uuid.uuid4().hex}"

        self.graph.add_node(

            patient_node,

            type="Patient",

            name=patient_name,

            age=age,

            gender=gender

        )

        # -----------------------------
        # Connect Medicines
        # -----------------------------

        for drug in medications:

            drug_node = self.find_drug(drug)

            if drug_node is None:
                continue

            self.graph.add_edge(

                patient_node,

                drug_node,

                relation="TAKES"

            )

        # -----------------------------
        # Diseases
        # -----------------------------

        for disease in diseases:

            disease_node = f"DISEASE_{disease}"

            if disease_node not in self.graph:

                self.graph.add_node(

                    disease_node,

                    type="Disease",

                    name=disease

                )

            self.graph.add_edge(

                patient_node,

                disease_node,

                relation="HAS_DISEASE"

            )

        # -----------------------------
        # Allergies
        # -----------------------------

        for allergy in allergies:

            allergy_node = f"ALLERGY_{allergy}"

            if allergy_node not in self.graph:

                self.graph.add_node(

                    allergy_node,

                    type="Allergy",

                    name=allergy

                )

            self.graph.add_edge(

                patient_node,

                allergy_node,

                relation="HAS_ALLERGY"

            )

        return patient_node

    # --------------------------------------------------

    def find_drug(self, drug_name):

        for node, data in self.graph.nodes(data=True):

            if data.get("type") != "Drug":
                continue

            if data["name"].lower() == drug_name.lower():

                return node

        return None

    # --------------------------------------------------

    def get_patient_drugs(

        self,

        patient_node

    ):

        drugs = []

        for _, target, edge in self.graph.out_edges(

            patient_node,

            data=True

        ):

            if edge["relation"] != "TAKES":
                continue

            drugs.append(

                self.graph.nodes[target]

            )

        return drugs

    # --------------------------------------------------

    def remove_patient(

        self,

        patient_node

    ):

        if patient_node in self.graph:

            self.graph.remove_node(

                patient_node

            )
        # ---------------------------------------------
    # Filter Patient Drugs
    # ---------------------------------------------

    def filter_interactions(

        self,

        interactions,

        medications

    ):

        if len(medications) == 0:

            return interactions

        meds = {

            x.lower()

            for x in medications

        }

        filtered = []

        for interaction in interactions:

            if interaction["drug"].lower() in meds:

                filtered.append(

                    interaction

                )

        return filtered