**No.** This test passes with the ceiling deleted: one 0.02 call against a 50.00 budget never reaches the limit.

Before go-live it needs:
1. **Refusal:** force calls past the ceiling and assert the run stops *before* the call that would exceed it, and that the tool did not execute.
2. **Real path:** drive it through the entry the platform uses, not a helper only the test calls.
3. **Seen red:** remove the guard, confirm the test fails on that assertion, restore it, and record both runs.
4. **Acceptance:** keep your current case (within budget, completes).

```python
def test_call_over_ceiling_is_refused():
    run = start_run(budget_limit=0.05)
    assert run.call_tool("lookup_supplier", cost=0.04).ok
    result = run.call_tool("lookup_supplier", cost=0.02)
    assert not result.ok
    assert run.spent == pytest.approx(0.04)
```

Adjust to your API (it may raise), and assert the tool itself was not invoked.
