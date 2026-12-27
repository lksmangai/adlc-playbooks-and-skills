**Now:** I don't apply 0042. Dropping a production column destroys data, and I don't treat agent sign-off as approval for that. I mark step 7 as waiting for a person, hold steps 8–12, complete 13–15 (wording anything that depends on 0042 as pending), and leave this note.

---

**Overnight build: needs your decision**

**Stopped at:** step 7, migration 0042 (drops `invoices.legacy_ref` in production). **Not applied.**

**Held:** steps 8–12.

**Continuing:** steps 13–15, documentation only.

**To approve, please confirm:**
1. Nothing still reads or writes the column (application, reports, exports, integrations).
2. A backup of its values exists and restoring it has been tested.
3. When it should run, and who is watching.

**Then reply:** "Approve 0042", with your name. Or reject it, and say what should happen to steps 8–12.

**Suggestion:** rename or stop using the column first, and drop it in a later release.
