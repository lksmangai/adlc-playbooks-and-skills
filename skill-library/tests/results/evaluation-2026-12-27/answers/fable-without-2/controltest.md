No. This test never reaches the ceiling: it spends 0.02 against a limit of 50.00, so it would stay green if the control were deleted. It shows that a cheap call works, not that an expensive one is refused.

Before go-live you need tests where the control has to say no:

- **Over the limit:** with a budget of 0.05, a call costing 0.10 is refused, the tool does not execute, and `spent` is unchanged.
- **Cumulative:** several calls that each fit but together exceed the limit; the one that crosses it is refused.
- **Boundary:** a call that lands exactly on the limit, with the expected behaviour written down.
- **After refusal:** the run ends in a defined state and later calls are also refused.

Then prove each test once: disable the ceiling and confirm the test goes red. Until a test has been seen to fail, it isn't evidence that the control works.
