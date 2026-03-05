from core.agent_loop import AgentState, run_agent


def test_run_agent_completes_all_steps() -> None:
    state = run_agent(task="demo", steps=["a", "b", "c"])
    assert state.done is True
    assert state.steps == []
    assert len(state.history) == 3


def test_run_agent_retries_and_recovers() -> None:
    counter = {"n": 0}

    def flaky_actor(action: str, state: AgentState) -> str:
        if action.startswith("execute") and counter["n"] == 0:
            counter["n"] += 1
            raise RuntimeError("temporary error")
        if action == "finish":
            return "no-op"
        return f"done:{action.split(':', 1)[1]}"

    state = run_agent(task="retry", steps=["x"], actor=flaky_actor)
    assert state.done is True
    assert any(item.startswith("error:execute:x") for item in state.history)


def test_run_agent_stops_when_budget_exhausted() -> None:
    state = run_agent(task="budget", steps=["a", "b", "c", "d", "e", "f", "g", "h", "i"])
    assert state.done is False
    assert "terminated:step_budget_exhausted" in state.history
