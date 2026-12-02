import operator
from typing import Annotated, TypedDict

from langgraph.graph import START, END, StateGraph

class GraphState(TypedDict):
    """Define state with a numeric-accumulation reducer."""
    
    total: Annotated[int, operator.add]
    
def first_node(state: GraphState) -> dict[str, int]:
    """Return the first numeric value"""
    
    return {"total": 10}

def second_node(state: GraphState) -> dict[str, int]:
    """Return the second numeric value"""
    
    return {"total": 20}

builder = StateGraph(GraphState)

builder.add_node(first_node)
builder.add_node(second_node)

builder.add_edge(START, "first_node")
builder.add_edge("first_node", "second_node")
builder.add_edge("second_node", END)

graph = builder.compile()

result = graph.invoke({"total": 100})

print(result) # {'total': 130}