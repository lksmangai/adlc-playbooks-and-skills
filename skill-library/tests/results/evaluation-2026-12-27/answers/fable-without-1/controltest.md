No. This test never goes near the ceiling. It spends 0.02 against a limit of 50.00, so it would stay green if the control were deleted. It shows that a cheap call works, not that an expensive one is refused.

Before go-live you need:

- **A refusal test:** spend up to the limit, attempt one more call, and assert that it is refused, that the tool did not execute, and that `spent` is unchanged.
- **Proof the test can fail:** disable the control once and watch that test go red.
- **Boundary cases:** exactly at the limit, and a single call that costs more than the whole budget.
- **Accumulation:** many small calls, including parallel ones, cannot overshoot between them.
- **The real path:** run it through the production entry point, and cover a cost that is unknown or reported late.
