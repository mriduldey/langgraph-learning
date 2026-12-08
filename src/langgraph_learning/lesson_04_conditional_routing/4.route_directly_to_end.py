from typing import Literal, NotRequired, TypedDict
from langgraph.graph import START, END, StateGraph

class GraphState(TypedDict):
    """Define the age-processing state."""
    age: int
    eligible: NotRequired[bool]
    message: NotRequired[str]
    
def evaluate_age(state: GraphState) -> dict[str, int]:
    """Prepare the age for evaluation."""
    return {"age": state["age"]}

def check_age(state: GraphState) -> dict[str, bool]:
    """Check if the age is eligible."""
    return {"eligible": state["age"] >= 18}

def route_age(state: GraphState) -> Literal["process_adult", "__end__"]:
    """Route the flow based on the age."""
    if state["age"] >= 18:
        return "process_adult"
    return END

def process_adult(state: GraphState) -> dict[str, str]:
    """Process the adult case."""
    return {"message": "Welcome to the party!"}

builder = StateGraph(GraphState);

builder.add_node(evaluate_age);
builder.add_node(check_age);
builder.add_node(process_adult);

# Define entry point
builder.add_edge(START, "evaluate_age");
builder.add_edge("evaluate_age", "check_age");

# Select the next node dynamically based on the age
builder.add_conditional_edges("check_age", route_age);

# Both branches can terminate execution
builder.add_edge("process_adult", END);

graph = builder.compile();

# graph.get_graph().draw_mermaid_png(
#     output_file_path="src\\langgraph_learning\\lesson_04_conditional_routing\\4.route_directly_to_end.png"
# )

print(graph.invoke({"age": 20}))  # Output: {'age': 20, 'eligible': True}
print(graph.invoke({"age": 15}))  # Output: {'age': 15, 'eligible': False}
