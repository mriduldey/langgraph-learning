from typing import TypedDict

from langgraph.graph import START, END, StateGraph

class GraphState(TypedDict):
    """Define graph state without reducers"""
    
    logs: list[str]


def first_node(state: GraphState) -> dict[str, list[str]]:
    """Return the first log entry"""
    
    return {"logs": ["first node executed"]}

def second_node(state: StateGraph) -> dict[str, list[str]]:
    """Return the second log entry"""
    
    return {"logs": ["Second node executed"]}


builder = StateGraph(GraphState)

builder.add_node(first_node)
builder.add_node(second_node)

builder.add_edge(START, "first_node")
builder.add_edge("first_node", "second_node")
builder.add_edge("second_node", END)

graph = builder.compile()

result = graph.invoke({"logs": []})

print(result) # {'logs': ['Second node executed']}