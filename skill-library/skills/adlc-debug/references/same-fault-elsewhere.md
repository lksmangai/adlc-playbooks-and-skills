# The same fault elsewhere

A confirmed cause is seldom alone. Whoever wrote one unchecked reply wrote others, and code gets copied. The fix closes one place; this finds the rest. Run it after the cause is confirmed and before the ledger is closed.

## When it is owed

| The confirmed cause | Search |
| --- | --- |
| A control missing, bypassed or failing open; an effect without approval or key; another tenant's data | Always, across the whole repository |
| A wrong assumption about a tool, a store or a format that other code also uses | Every caller of that tool, store or format |
| A typing slip with no pattern behind it | Not owed. Say so in the ledger |

## The search

1. **Write the cause as a sentence about code, not about the symptom.** "A lookup error is returned as an empty list", not "the customer was not found".
2. **Write a pattern that matches the known fault and nothing else.** Run it on the version before the fix. If it does not find the fault, the cause is not understood yet: go back to the ledger.
3. **Widen one thing at a time**: another function name, then another file type, then another way of writing the same mistake. After each change read every new match.
4. **Stop widening when more than half of the new matches are harmless.** Keep the last pattern that was worth reading. Write down the ones that were not, so nobody tries them again.
5. **Look where the pattern cannot.** The same mistake in a prompt, a manifest, a configuration file, a second language, or a copy of this code in another repository.
6. **Judge each match on its own.** It is a new claim: confirmed, needs validation or rejected, by the rule in **adlc-code-review**. A match that looks the same may be guarded two lines above.

## What to do with what it finds

- The change in hand still fixes one cause. Each further place gets its own test seen to fail. Fix it here only when it is the same line of reasoning and a reviewer can read them together; otherwise record it with an owner.
- One that is live and can do harm is an incident now, not a backlog row: **adlc-operate**.
- Three or more places means the design invites the mistake. Fix it once at the choke point, or make the wrong call impossible to write.
- Leave something that stops the next one: a lint rule, a fitness function or a ratchet built from the pattern (**adlc-harness-guard**). It is proved red on the version before the fix.

## In the ledger

```
Same fault elsewhere: pattern [the command]   finds the original: yes
  widened to [the command] - [n] matches read: [a] confirmed, [b] needs validation, [c] harmless
  not searched: [prompts | other repositories | generated code - why]
  stops the next one: [rule or test id | none - why]
```

"Searched, none found" is a result only with the command beside it.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#faultelsewhere
