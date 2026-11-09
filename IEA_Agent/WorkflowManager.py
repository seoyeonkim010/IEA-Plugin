from IEA_Agent.state import InputState, OutputState, OverallState
from IEA_Agent.reasoner import Reasoner
from IEA_Agent.PineconeDBManager import PineconeDBManager
from langgraph.graph import StateGraph
from langgraph.graph import START, END
from typing import Literal
class WorkflowManager:
    def __init__(self):
        # Construct the path relative to the current file's directory.
        self.reasoner = Reasoner()
        self.PineconeDBManager = PineconeDBManager()
    def create_workflow(self) -> StateGraph:
        """Create and configure the workflow graph."""
        workflow = StateGraph(OverallState, input=InputState, output=OutputState)
        
        # Add nodes to the graph
        workflow.add_node("Retrieve Examples", self.PineconeDBManager.retrieval_node)
        workflow.add_node("Reasoner", self.reasoner.run)
        workflow.add_node("Save Example", self.PineconeDBManager.save_example)
        # Add edges to the graph
        workflow.add_edge(START, "Retrieve Examples")
        workflow.add_edge("Retrieve Examples", "Reasoner")
        workflow.add_conditional_edges("Reasoner",self.should_continue)
        workflow.add_edge("Save Example", END)
        return workflow
    def should_continue(self, state: dict) -> Literal["Retrieve Examples", "Save Example"]:
        if state['next'] == 'Thought':
            return "Retrieve Examples"
        else:
            return "Save Example"
    def returnGraph(self):
        return self.create_workflow().compile()