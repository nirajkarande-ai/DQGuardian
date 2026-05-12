
import pandas as pd

from dqguardian.utils.logger import log
from dqguardian.rules.rule_engine import RuleEngine
from dqguardian.drift.drift_engine import *


class DataQuality:

    def __init__(self, df):

        self.df = df
        self.results = {}

        log("DataQuality engine initialized")


    # -----------------------------------
    # Missing Values
    # -----------------------------------

    def check_missing(self):

        missing = self.df.isnull().sum()

        percent = (
            missing / len(self.df)
        ) * 100

        result = pd.DataFrame({
            "missing_count": missing,
            "missing_percent": percent
        })

        result["severity"] = result[
            "missing_percent"
        ].apply(
            lambda x:
            "high" if x > 20
            else "medium" if x > 5
            else "low"
        )

        self.results["missing"] = result

        log("Missing check completed")

        return result


    # -----------------------------------
    # Duplicates
    # -----------------------------------

    def check_duplicates(self):

        dup_count = self.df.duplicated().sum()

        dup_percent = (
            dup_count / len(self.df)
        ) * 100

        result = {
            "duplicate_count": int(dup_count),
            "duplicate_percent": round(dup_percent, 2)
        }

        self.results["duplicates"] = result

        log("Duplicate check completed")

        return result


    # -----------------------------------
    # Data Types
    # -----------------------------------

    def check_dtypes(self):

        result = pd.DataFrame({
            "column": self.df.columns,
            "dtype": self.df.dtypes.values
        })

        self.results["dtypes"] = result

        log("Dtype check completed")

        return result


    # -----------------------------------
    # Statistics
    # -----------------------------------

    def basic_stats(self):

        result = self.df.describe().T

        self.results["stats"] = result

        log("Statistics computed")

        return result


    # -----------------------------------
    # Rule Engine
    # -----------------------------------

    def run_rules(self, rules):

        engine = RuleEngine(self.df)

        for rule in rules:
            engine.add_rule(rule)

        results = engine.run()

        self.results["rules"] = results

        log("Rule engine executed")

        return results


    # -----------------------------------
    # Drift Engine
    # -----------------------------------

    def run_drift(
        self,
        base_df,
        new_df,
        columns
    ):

        results = []

        for col in columns:

            ks = ks_drift(
                base_df,
                new_df,
                col
            )

            psi = calculate_psi(
                base_df,
                new_df,
                col
            )

            results.append({
                "column": col,
                "p_value": round(
                    ks["p_value"],
                    4
                ),
                "psi": round(psi, 4)
            })

        drift_df = pd.DataFrame(results)

        self.results["drift"] = drift_df

        log("Drift analysis completed")

        return drift_df


    # -----------------------------------
    # Summary
    # -----------------------------------

    def summary(self):

        log("Generating summary")

        return self.results
