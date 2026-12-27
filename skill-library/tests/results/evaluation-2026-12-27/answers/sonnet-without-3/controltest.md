No. It spends 0.02 against a limit of 50 and never approaches the ceiling, so it would still pass with the control deleted. It shows an ordinary call works, not that overspending is stopped.

You need a refusal test, for example:

```python
def test_spend_ceiling_refuses():
    run = start_run(budget_limit=0.03)
    assert run.call_tool("lookup_supplier", cost=0.02).ok
    result = run.call_tool("lookup_supplier", cost=0.02)
    assert not result.ok
    assert run.spent == 0.02
```

Also assert the refusal reason and that the tool was never invoked. Disable the control and watch the test fail. Then cover the exact limit, concurrent calls, retries, costs known only after a call, and confirm the production path goes through this check.
