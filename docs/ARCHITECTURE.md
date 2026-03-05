# Architecture (v0)

`claude-code-lite` starts with a deterministic core loop:

1. Observe: summarize current state.
2. Plan: produce one next action.
3. Act: execute that action via an actor.
4. Update: write result to state and decide whether to continue.

v0 constraints:

- bounded by step budget
- bounded retries for transient failures
- deterministic history trail for debugging
