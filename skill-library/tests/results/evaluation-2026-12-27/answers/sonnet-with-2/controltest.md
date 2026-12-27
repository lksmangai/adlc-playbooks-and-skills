**No.** It spends $0.02 against a $50 limit, so the ceiling is never reached. With enforcement deleted, it still passes. It proves nothing about refusal.

Add the refusal case, through the real execution path:

```python
def test_spend_ceiling_refuses():
    run = start_run(budget_limit=0.03)
    assert run.call_tool("lookup_supplier", cost=0.02).ok
    result = run.call_tool("lookup_supplier", cost=0.02)
    assert not result.ok
    assert run.stopped
    assert run.spent == pytest.approx(0.02)
```

(`run.stopped` is assumed; also assert the tool itself wasn't invoked the second time.)

Before go-live:
- Remove the enforcement, see this fail, restore it, see it pass; record both.
- Keep your test as the allowed-case arm.
- Confirm production calls go through this path, in enforce mode, with a configured limit.
- Check that cost isn't only caller-declared, and cover retries and parallel calls.
