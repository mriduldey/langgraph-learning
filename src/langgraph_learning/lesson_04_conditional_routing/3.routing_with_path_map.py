from typing import Literal, NotRequired, TypedDict
from langgraph.graph import START, END, StateGraph

class GraphState(TypedDict):
    """Define the shared graph state."""
    score: int
    result: NotRequired[Literal["passed", "failed"]]
    
def evaluate_score(state: GraphState) -> dict[str, int]:
    """Prepare the score for evaluation."""
    return {"score": state["score"]}

def route_score(state: GraphState) -> Literal["pass", "fail"]:
    """Route the flow based on the score."""
    if state["score"] >= 40:
        return "pass"
    return "fail"

def handle_pass(state: GraphState) -> dict[str, str]:
    """Handle the pass case."""
    return {"result": "passed"}

def handle_fail(state: GraphState) -> dict[str, str]:
    """Handle the fail case.""" 
    return {"result": "failed"}

builder = StateGraph(GraphState);

builder.add_node(evaluate_score);
builder.add_node(handle_pass);
builder.add_node(handle_fail);

# Use a path map to define the routing logic
ROUTES = {
    "pass": "handle_pass",
    "fail": "handle_fail"
}

# Define entry point
builder.add_edge(START, "evaluate_score"); 

# Select the next node dynamically based on the score using the path map
builder.add_conditional_edges("evaluate_score", route_score, path_map=ROUTES);

# Both branches can terminate execution
builder.add_edge("handle_pass", END);
builder.add_edge("handle_fail", END);

graph = builder.compile();

print(graph.invoke({"score": 45}))  # Output: {'score': 45, 'result': 'passed'}
print(graph.invoke({"score": 35}))  # Output: {'score': 35, 'result': 'failed'}
