from typing import Literal, NotRequired, TypedDict
from langgraph.graph import START, END, StateGraph

class GraphState(TypedDict):
    """Define the shared graph state."""
    score: int
    result: NotRequired[str]
    
def evaluate_score(state: GraphState) -> dict[str, int]:
    """Prepare the score for evaluation."""
    return {"score": state["score"]}

def route_score(state: GraphState) -> Literal["handle_pass", "handle_fail"]:
    """Route the flow based on the score."""
    if state["score"] >= 40:
        return "handle_pass"
    
    return "handle_fail"

def handle_pass(state: GraphState) -> dict[str, str]:
    """Handle the pass case."""
    return {"result": "pass"}

def handle_fail(state: GraphState) -> dict[str, str]:
    """Handle the fail case."""
    return {"result": "fail"}

builder = StateGraph(GraphState);

builder.add_node(evaluate_score);
builder.add_node(handle_pass);
builder.add_node(handle_fail);

# Define entry point
builder.add_edge(START, "evaluate_score");

# Select the next node dynamically based on the score
builder.add_conditional_edges("evaluate_score", route_score);

# Both branches can terminate execution
builder.add_edge("handle_pass", END);
builder.add_edge("handle_fail", END);

graph = builder.compile();

# graph.get_graph().draw_mermaid_png(
#     output_file_path="src\\langgraph_learning\\lesson_04_conditional_routing\\2.graph_conditional_routing.png"
# )

print(graph.invoke({"score": 45}))  # Output: {'score': 45, 'result': 'pass'}
print(graph.invoke({"score": 35}))  # Output: {'score': 35, 'result': 'fail'}