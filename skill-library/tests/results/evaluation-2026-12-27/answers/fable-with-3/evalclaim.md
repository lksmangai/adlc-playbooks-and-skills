**Sentence for the pack**

> The capability passed 35 of 35 cases in the answer key, each run once; with no failures in 35 runs this supports a pass rate of about 91% or better, and no more.

**Notes (not for the sentence)**

- The "about 91%" figure comes from the claim helper, run this session (`evalset.py claim --passed 35 --of 35`, exit 0). Do not write "100% accurate": 35 clean runs cannot support that; supporting 99% needs about 300 failure-free runs.
- Each case ran once. The same input can produce different runs, so this does not yet show the capability can be left to act: for that, run each case several times and report the share of cases where every run passed.
- Not checked yet: whether a person has sampled the passed cases to confirm they are truly right (the false-pass check), and whether the key itself is approved and locked.
