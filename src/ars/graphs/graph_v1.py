from langgraph.graph import StateGraph, END
from ars.state import AgentState
from ars.agents.planner import run_planner
from ars.agents.researcher import run_researcher
from ars.agents.writer import run_writer

def build_graph():
    g = StateGraph(AgentState)
    g.add_node("planner", run_planner)
    g.add_node("researcher", run_researcher)
    g.add_node("writer", run_writer)
    g.set_entry_point("planner")
    g.add_edge("planner", "researcher")
    g.add_edge("researcher", "writer")
    g.add_edge("writer", END)
    return g.compile()
