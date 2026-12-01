# NOTE: run3o (and run3p, an identical copy for the second run)

run3o = run3m plus one new item, D-16: "I can't pay it. Do I still have to respond?" Nothing else changed.

D-16 answer = rule statements only, drawn from the verbatim leginfo text saved Dec 1:
- CCP 585(a): default and judgment when no response is filed in time (both versions; same rule)
- CCP 685.010: interest on a money judgment (10 percent, or 5 percent for many personal-debt and medical judgments entered or renewed on or after Jan 1, 2023)
- CCP 695.010(a): all property is subject to enforcement unless the law says otherwise
- CCP 703.010: exemptions apply to enforcement (except foreclosure judgments)
Guidance, the unsourced "can't pay is not a reason to skip" inference, and scope exclusions live in fields the Checker does not read.

Not covered on purpose (detail creep): wage garnishment percentages, exempt-property lists, judgment renewal, fees in default judgments, bankruptcy.

Cost (dry run, nothing sent): about $0.27 expected per pass, $0.47 worst case. Ledger before: $10.71.

Commands (Andy runs):
- Run 1: python3 ~/Developer/a2j-ai/playbooks/california-debt/run1/checker.py --run --dir ~/Developer/a2j-ai/playbooks/california-debt/run3o --only D-16
- Run 2: same with run3p

Label stays "Not yet checked" until two agreeing clean runs.

## Result (Dec 1, 12:40 ET)
run3o: 23 of 29 claims fully supported, 4 flags. run3p: 16 of 22, 4 flags. Label stays Not yet checked.
Both runs raised the same two real problems (so these are not noise):
1. The 703.010(b) foreclosure sentence was too broad. The statute carves out liens created under the enforcement division and attachment liens. Fix: sentence removed; foreclosure judgments now listed as not covered.
2. The 685.010 5 percent text left out qualifiers: rate and dollar caps apply to the principal amount; "debtor" means a natural person; "due or owing" excludes tort or fraud debts and employee judgments; the credit card must be as defined in Civil Code 1747.02(a). Fix: added.
Everything else on default and judgment under CCP 585 was supported in both runs, quotes verified. Revised wording is in run3q (and run3r, identical copy). Spend for these two runs about $0.32 (ledger $11.03).
