def evaluation_score(state: dict) -> dict:
    """Determine the result using an if/else condition."""
    if state["score"] >= 40:
        return {"result": "pass"}
    
    return {"result": "fail"}

state = {"score": 45}

state.update(evaluation_score(state))

print(state)  # Output: {'score': 45, 'result': 'pass'}