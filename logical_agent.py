
class LogicalAgent:

    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        self.name = "Logical Agent"

    def check_condition(self, condition):
        if condition not in self.kb.facts:
            return False

        return self.kb.get_fact(condition) == True

    def evaluate_rules(self):
        results = []

        for rule in self.kb.get_all_rules():
            conditions = rule["conditions"]
            conclusion = rule["conclusion"]

            if all(self.check_condition(c) for c in conditions):
                results.append(conclusion)

        return results

    def communicate(self, message):
        return {
            "agent": self.name,
            "message": message,
            "results": self.evaluate_rules()
        }
