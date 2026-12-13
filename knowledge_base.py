
class KnowledgeBase:

    def __init__(self):
        self.facts = {}
        self.rules = []

    def add_fact(self, name, value):
        self.facts[name] = value

    def add_rule(self, conditions, conclusion):
        self.rules.append({
            "conditions": conditions,
            "conclusion": conclusion
        })

    def get_fact(self, name):
        return self.facts.get(name)

    def get_all_facts(self):
        return self.facts

    def get_all_rules(self):
        return self.rules
