# One model between the systems

An overlay that reads three systems has three words for one thing, three identifiers for one party and three ideas of what a date means. If each agent learns each system's shape, every agent breaks when any system changes. Put one model in the middle, with an adapter on each side.

| The model holds | The rule |
| --- | --- |
| Objects and fields, in the words of the business | A field enters when two capabilities need it, not before |
| A map of identities: this record there is that record here | A match is exact, or a proposal with a confidence that a person confirms once; a confirmed match is kept |
| Where each value came from, and when it was read | An agent never acts on a value whose source and age it cannot state |
| Which system is the authority for each field | One authority for a field. The model is never the authority: it is a reading |

## Writing it

1. List the business objects the work in scope touches. Stop there.
2. For each field: its meaning in one sentence, its type, the authority system, how stale it may be.
3. For each system: the adapter's mapping in and out, and what it does with a value it cannot map (never drop it silently: raise it).
4. The identity map: what makes two records the same, which matches are exact, who confirms the rest.
5. Version it. Adding a field is minor. Changing what a field means is major, and every capability that reads it is re-evaluated.

## Differences

When two systems disagree about one object, report the difference and, where the evidence allows, its kind: a timing lag, a keying error, a real change one side has not received. Give the person the difference with its likely cause marked as inferred. The judgement stays theirs.

## Why it pays twice

The adapter is the only place that knows a system. When the incumbent is replaced on Path M or Path R, the adapter is rewritten and the capabilities are not. The identity map and the record of differences are what a migration needs first.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/#canonical
