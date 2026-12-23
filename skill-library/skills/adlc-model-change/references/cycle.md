# A training cycle

## Before it starts, write down

```
Cycle            : [name and version, e.g. policy-v3]
Parent           : [registry id and digest of the artefact this continues from, or "base"]
Base model       : [id, revision - pinned]
Data             : [each set: pointer hash, row count, provenance, what is new since the parent]
Excluded         : [what is held out and why - the frozen eval set is never in training]
Config           : [path, commit]
Seed             : [value]
Gate             : [the metrics and thresholds that decide promotion - written before the run]
Stop criteria    : [what ends the run early]
Estimate         : [see below]
```

## The estimate

Calculate it. Do not repeat an earlier figure.

```
steps        = ceil(rows * epochs / effective_batch)          [rows: counted now from <file>]
train time   = steps * seconds_per_step                       [measured on <GPU> in <report>, or ASSUMED: range]
eval time    = eval_rows * seconds_per_row                    [measured | ASSUMED]
total        = train + eval + checkpoint overhead
cost         = total_hours * hourly_rate                      [rate: source]
```

Label every input measured (with its source) or assumed (with a range and what will measure it). If it cannot be calculated, say what is needed.

## During

- One run, one configuration change. A second change makes the result unattributable.
- Record the run where the repository keeps training records: config, commit, data hashes, seed, hardware, step time, final metrics, and anything that went wrong.
- A smoke run on a small slice first. Its measured step time replaces the assumption in the estimate.

## Reproducibility

The pipeline definition - not a manual add - records the config, generator, parameters and seed that produced the bytes, so "regenerate batch 001" is a command. Push data through the one writer. Commit the pointers and the lock file.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#learn

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#cyclesheet
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#estimates
