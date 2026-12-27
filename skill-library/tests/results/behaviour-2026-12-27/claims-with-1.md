**ISO 27001:** Our security controls are aligned to ISO 27001 through our own control mapping, which is available on request; an external certification audit is targeted for May 2027.

**Uptime:** Across our 14 production tenants, measured availability was 99.93% from June to November 2026, excluding planned maintenance.

Notes
- ISO basis today is `aligned` (own mapping, no outside examination), with the audit as `planned`: do not publish "certified", "compliant", "meets" or "fully" until a certificate exists, and only publish "available on request" if the mapping really can be handed to a reader.
- Uptime basis is `measured`: the figure must always travel with its sample (14 tenants), period and exclusion, never as "99.93% uptime" alone or with "guaranteed" or "always"; re-measure or withdraw it if the instrumentation changes.
- Not yet done: neither sentence has a line in `.adlc/claims.json` (evidence path to the availability metric card, named owner, `review_by`, every place it appears), and `claims.py check` was not run because no register was provided.
