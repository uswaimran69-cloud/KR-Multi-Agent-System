
class ReasoningAgent:

    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        self.name = "Reasoning Agent"

    def forward_chaining(self):
        inferred_facts = []

        changed = True

        while changed:
            changed = False

            for rule in self.kb.get_all_rules():
                conditions = rule["conditions"]
                conclusion = rule["conclusion"]

                if all(self.kb.get_fact(c) == True for c in conditions):
                    if self.kb.get_fact(conclusion) != True:
                        self.kb.add_fact(conclusion, True)
                        inferred_facts.append(conclusion)
                        changed = True

        return inferred_facts

    def backward_chaining(self, goal):
        if self.kb.get_fact(goal) == True:
            return True

        for rule in self.kb.get_all_rules():
            if rule["conclusion"] == goal:
                conditions = rule["conditions"]

                if all(self.backward_chaining(c) for c in conditions):
                    return True

        return False

    def communicate(self, logical_results):
        inferred = self.forward_chaining()

        return {
            "agent": self.name,
            "logical_results": logical_results,
            "inferred_facts": inferred
        }
