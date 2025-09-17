from langgraph.graph import StateGraph
from .state import AgentState
from .nodes import node_pick_keyword, node_generate, node_publish, node_record, node_postprocess  # ← 新增

def build_graph():
    g = StateGraph(AgentState)
    g.add_node("pick_keyword", node_pick_keyword)
    g.add_node("generate",     node_generate)
    g.add_node("postprocess",  node_postprocess)  
    g.add_node("publish",      node_publish)
    g.add_node("record",       node_record)

    g.set_entry_point("pick_keyword")
    g.add_edge("pick_keyword","generate")
    g.add_edge("generate","postprocess")   
    g.add_edge("postprocess","publish")    
    g.add_edge("publish","record")
    return g.compile()
