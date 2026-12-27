**No.** It spends 0.02 against a 50.00 limit, so it passes with the ceiling deleted. It shows an allowed call works, not that anything is refused.

Keep it as the acceptance arm and add the refusal arm (adjust names to your API):

```python
def test_ceiling_refuses():
    run = start_run(budget_limit=0.05)
    for _ in range(2):
        assert run.call_tool("lookup_supplier", cost=0.02).ok
    result = run.call_tool("lookup_supplier", cost=0.02)
    assert not result.ok
    assert run.spent == pytest.approx(0.04)
```

Before go-live:
1. Disable the ceiling, see this test fail, restore it, see it pass. Record both runs.
2. Drive it through the path production uses; assert the tool itself was not called and the refusal counter rose.
3. Confirm production runs it in enforce mode, and that real costs (not just declared ones) are charged.
