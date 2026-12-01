# NOTE: run3m (and run3n, an identical copy for the second run)

run3m = run3l with the D-04 and D-12 **answers** rewritten so they describe both versions of CCP 415.20 and CCP 473 side by side. The text then stays correct before and after the January 1, 2027 change, with no later tense edit. No new legal claims were added; the January 1, 2027 statements are the ones already in the item.

Because answer text changed, D-04 and D-12 need two agreeing Checker runs (run3m, then run3n). All other items keep their run3j results.

Cost estimate (dry run, nothing sent): about $0.48 expected per pass for D-04 and D-12 together ($0.88 worst case). Ledger before this run: $10.32 of the script's $15 budget.

Commands (Andy runs them; see sessions/2026-12-01.md for the step-by-step):
- Run 1: `python3 ~/Developer/a2j-ai/playbooks/california-debt/run1/checker.py --run --dir ~/Developer/a2j-ai/playbooks/california-debt/run3m --only D-04,D-12`
- Run 2: same with `run3n` in place of `run3m`.

If both runs agree and are clean, the run3m wording becomes the current D-04 and D-12. If not, keep the run3j wording and read the Checker's notes.

## Result (Dec 1, 11:44-11:47 ET)
Both Checker runs finished and agree, with no unsupported claims.
- run3m: D-04 22 of 22 claims supported, D-12 14 of 14. Label Source-read for both.
- run3n: D-04 21 of 21, D-12 15 of 15. Label Source-read for both.
- Each item has one flag per run. All four are the same informational "date_change" note (the January 1, 2027 version differs from the current one); they are not errors.
- All quoted passages were found word for word in the saved source text.
- Actual spend for the two runs: about $0.40 (ledger $10.31 to $10.71).
Under the project rule (two agreeing clean runs), the run3m wording of D-04 and D-12 is now the current text. All other items keep their earlier results.
