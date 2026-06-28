from pathlib import Path
import pandas as pd


class DataManager:

    def __init__(self):

        # backend/
        self.base_dir = Path(__file__).resolve().parent.parent

        # backend/data/
        self.data_dir = self.base_dir / "data"

        # backend/data/processed/
        self.processed_dir = self.data_dir / "processed"

        # backend/data/knowledge/
        self.knowledge_dir = self.data_dir / "knowledge"

        print("\nLoading RxEats Database...\n")

        # -------------------------
        # Processed Data
        # -------------------------

        self.foods = self.load_csv(
            self.processed_dir,
            "foods_master.csv"
        )

        self.nutrient_metadata = self.load_csv(
            self.processed_dir,
            "nutrient_metadata.csv"
        )

        # -------------------------
        # Knowledge Base
        # -------------------------

        self.drugs = self.load_csv(
            self.knowledge_dir,
            "drugs.csv"
        )

        self.nutrients = self.load_csv(
            self.knowledge_dir,
            "nutrients.csv"
        )

        self.compounds = self.load_csv(
            self.knowledge_dir,
            "compounds.csv"
        )

        self.food_groups = self.load_csv(
            self.knowledge_dir,
            "food_groups.csv"
        )

        self.food_group_mapping = self.load_csv(
            self.knowledge_dir,
            "food_group_mapping.csv"
        )

        self.food_thresholds = self.load_csv(
            self.knowledge_dir,
            "food_nutrient_thresholds.csv"
        )

        self.interactions = self.load_csv(
            self.knowledge_dir,
            "interactions.csv"
        )

        self.mechanisms = self.load_csv(
            self.knowledge_dir,
            "mechanisms.csv"
        )

        self.explanations = self.load_csv(
            self.knowledge_dir,
            "interaction_explanations.csv"
        )

        print("\nRxEats Database Loaded Successfully!\n")

    # --------------------------------------------------

    def load_csv(self, folder, filename):

        filepath = folder / filename

        if not filepath.exists():
            print(f"❌ Missing: {filepath}")
            return pd.DataFrame()

        df = pd.read_csv(filepath)

        print(f"✅ {filename:<35} {len(df)} rows")

        return df

    # --------------------------------------------------

    def get_foods(self):
        return self.foods

    def get_drugs(self):
        return self.drugs

    def get_nutrients(self):
        return self.nutrients

    def get_compounds(self):
        return self.compounds

    def get_food_groups(self):
        return self.food_groups

    def get_food_group_mapping(self):
        return self.food_group_mapping

    def get_food_thresholds(self):
        return self.food_thresholds

    def get_interactions(self):
        return self.interactions

    def get_mechanisms(self):
        return self.mechanisms

    def get_explanations(self):
        return self.explanations