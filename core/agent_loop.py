from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, List


@dataclass
class AgentState:
    task: str
    steps: List[str] = field(default_factory=list)
    history: List[str] = field(default_factory=list)
    done: bool = False
    step_budget: int = 8
    max_retries: int = 2


def observe(state: AgentState) -> str:
    return f"task={state.task}; steps_left={len(state.steps)}; history={len(state.history)}"


def plan(state: AgentState) -> str:
    if not state.steps:
        return "finish"
    return f"execute:{state.steps[0]}"


def act(action: str, _: AgentState) -> str:
    if action == "finish":
        return "no-op"
    _, step = action.split(":", 1)
    return f"done:{step}"


def update(state: AgentState, action: str, result: str) -> None:
    state.history.append(f"{action} -> {result}")
    if action == "finish":
        state.done = True
        return
    state.steps.pop(0)
    if not state.steps:
        state.done = True


def _safe_act(state: AgentState, action: str, actor: Callable[[str, AgentState], str]) -> str:
    for attempt in range(state.max_retries + 1):
        try:
            return actor(action, state)
        except Exception as exc:  # pragma: no cover
            state.history.append(f"error:{action} -> {exc}")
            if attempt >= state.max_retries:
                raise
    raise RuntimeError("unreachable")


def run_agent(
    task: str,
    steps: List[str],
    *,
    actor: Callable[[str, AgentState], str] = act,
) -> AgentState:
    state = AgentState(task=task, steps=steps.copy())

    while not state.done and state.step_budget > 0:
        _ = observe(state)
        action = plan(state)
        result = _safe_act(state, action, actor)
        update(state, action, result)
        state.step_budget -= 1

    if state.step_budget == 0 and not state.done:
        state.history.append("terminated:step_budget_exhausted")

    return state
