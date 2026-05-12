
class Rule:

    def __init__(self, name, condition, severity="medium"):
        self.name = name
        self.condition = condition
        self.severity = severity

    def apply(self, df):

        mask = self.condition(df)

        failed = df[~mask]

        return {
            "rule_name": self.name,
            "failed_count": len(failed),
            "failure_rate": len(failed)/len(df),
            "severity": self.severity
        }


class RuleEngine:

    def __init__(self, df):
        self.df = df
        self.rules = []

    def add_rule(self, rule):
        self.rules.append(rule)

    def run(self):

        results = []

        for rule in self.rules:
            results.append(rule.apply(self.df))

        return results
