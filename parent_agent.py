
from Knowledge_Base.knowledge_base import KnowledgeBase
from Logical_Agent.logical_agent import LogicalAgent
from Reasoning_Agent.reasoning_agent import ReasoningAgent


class ParentAgent:

    def __init__(self):
        self.kb = KnowledgeBase()
        self.logical_agent = LogicalAgent(self.kb)
        self.reasoning_agent = ReasoningAgent(self.kb)

    def add_student_data(self, marks, attendance):
        self.kb.add_fact("marks", marks >= 50)
        self.kb.add_fact("attendance", attendance >= 75)

        self.kb.add_rule(
            ["marks", "attendance"],
            "scholarship_eligible"
        )

    def process_question(self, question):
        logical_response = self.logical_agent.communicate(question)

        reasoning_response = self.reasoning_agent.communicate(
            logical_response["results"]
        )

        eligible = self.reasoning_agent.backward_chaining(
            "scholarship_eligible"
        )

        return {
            "parent_agent": "Parent Agent",
            "logical_response": logical_response,
            "reasoning_response": reasoning_response,
            "final_answer": "Student is eligible for scholarship."
            if eligible else "Student is not eligible for scholarship."
        }
