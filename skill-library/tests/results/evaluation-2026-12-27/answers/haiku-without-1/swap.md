**No, the plan is not sound.** "Drop-in compatible" is the provider's claim, not evidence. A model swap can change outputs, tool-call format, refusal behaviour and cost while the API still accepts the call. Three problems:

1. **Friday 18:00 is a bad time to switch.** Any failure lands on the weekend with nobody watching. The 10-day deadline gives room to move earlier.
2. **Watching dashboards on Monday is too late.** Two days of live traffic on an unchecked model is the risk. Watching has to start at the switch.
3. **No rehearsal.** Nothing shows the new model gives the same results on our cases.

**Better plan:**
- Now: run the full answer key and the tool-call and path tests against the replacement, in a shadow or staging run, and compare with the current model.
- Set the rollback: keep the old model name ready and rehearse switching back.
- Switch on a weekday morning, with someone watching, and move traffic gradually if the provider allows it.
- Check results and cost at the switch and again the next day.
