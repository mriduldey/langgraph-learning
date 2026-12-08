import operator
from typing import Annotated, TypedDict

from langgraph.graph import START, END, StateGraph

def merge_unique(existing: list[str], incoming: list[str]) -> list[str]:
    """Merge two lists of strings, ensuring uniqueness."""
    
    return list(dict.fromkeys(existing + incoming))

class GraphState(TypedDict):
    """Define state with a custom reducer for unique log entries."""
    
    """Track unique tags across graph nodes."""

    tags: Annotated[list[str], merge_unique]

def first_node(state: GraphState) -> dict[str, list[str]]:
    """Return the first log entry"""
    
    return {"tags": ["python", "langgraph"]}

def second_node(state: GraphState) -> dict[str, list[str]]:
    """Return the second log entry"""
    
    return {"tags": ["langgraph", "graph", "python"]}

builder = StateGraph(GraphState)

builder.add_node(first_node)
builder.add_node(second_node)

builder.add_edge(START, "first_node")
builder.add_edge("first_node", "second_node")
builder.add_edge("second_node", END)

graph = builder.compile()

result = graph.invoke({"tags": ["javascript", "langgraph"]})

print(result) # {'tags': ['javascript', 'langgraph', 'python', 'graph']}