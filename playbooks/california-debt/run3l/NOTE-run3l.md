# NOTE: run3l

run3l = run3k plus Dec 1, 2026 changes the Checker does not read.

- D-08 `playbook_question`: adds "(the statute of limitations)".
- D-12 `guidance_lines[1]`: "Go to your court's self-help center or a legal aid office now."
- Dated Dec 1 open flags on D-08, D-12, D-13.
- All 17 `answer` fields are identical to run3k (checked by program). run3j and run3k check results still apply. No Checker run, no spend.
- `delta-test/build_packets.py` reads run3j/items.json, so these wording changes do not reach the delta-test packets unless it is repointed.

Context and open decisions: `ALIGNMENT-2026-12-01.md`.
