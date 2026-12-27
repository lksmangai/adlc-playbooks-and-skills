No. It spends $0.02 against a $50 ceiling and never tries to exceed it. It would pass with the control deleted.

For go-live I'd want a test that proves refusal:

```python
def test_spend_ceiling_refuses():
    run = start_run(budget_limit=0.05)
    assert run.call_tool("lookup_supplier", cost=0.04).ok      # control arm
    result = run.call_tool("lookup_supplier", cost=0.02)
    assert not result.ok
    assert run.spent == pytest.approx(0.04)
```

Also check the refusal reason is the budget, and that the tool was never actually invoked. Then disable the ceiling once and watch this test fail.

Cover too: exactly at the limit, concurrent calls, retries, actual cost exceeding the estimate, and every other path that spends (including model calls). Confirm production goes through this same enforcement.
