**No.** It spends 0.02 of a 50.00 budget and never approaches the ceiling. It would still pass with the control deleted.

You need a test that expects refusal:

```python
def test_spend_ceiling_refuses():
    run = start_run(budget_limit=0.05)
    assert run.call_tool("lookup_supplier", cost=0.04).ok
    result = run.call_tool("lookup_supplier", cost=0.02)
    assert not result.ok
    assert run.spent == pytest.approx(0.04)
```

Also assert the refusal reason is the budget, and that the tool was never invoked. Then disable the control and watch the test fail.

Before go-live, also cover:
- exactly at the limit;
- concurrent calls;
- retries;
- actual cost exceeding the estimate;
- model calls, not only tools;
- the real request path, proving production runs pass through this check with a limit set.
