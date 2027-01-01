<a id="civiclibrary-agent-notes"></a>

# Townlight Library Agent Notes

Do not implement patron-record access, circulation actions, holds, fines, ILS replacement, live LLM calls, or library connectors in v0.2.0.

Use `townlight-core==1.3.0.dev6` and do not import from Townlight Core placeholder packages.

ForkCommons Agent-Ready Standard v1.0 wiring lives in `civiclibrary/agent_ready.py` (mounted from `civiclibrary/main.py`) with `install-manifest.json`, `docs/AGENT-API.md`, `docs/llms.txt`, and `tests/test_agent_ready.py`. Keep discovery, public OpenAPI, operator policy/tokens/audit, MCP, and the human-only gates aligned when routes change.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
