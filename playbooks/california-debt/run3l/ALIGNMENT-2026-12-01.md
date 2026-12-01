# Alignment note: Stanford Legal Design Lab research, exemplar guides, real search queries

*Dec 1, 2026. Working note, not a source and not attorney-reviewed. It says what the outside material implies for this playbook, what run3l changed, and what is left for Andy to decide. Facts about outside sites come from pages read on Dec 1, 2026; anything read only as a search snippet is marked.*

## 1. What run3l changed (and what it did not)

No answer text changed (checked by program: all 17 `answer` fields identical to run3k). The Checker reads only `answer`, so the run3j/run3k results still apply and no run or spend is needed.

| Item | Change | Why |
|---|---|---|
| D-08 | Reader question now ends "(the statute of limitations)" | Real queries use that phrase ("What resets the statute of limitations on debt collection?") |
| D-12 | Guidance line 2: "See a lawyer or a court self-help center now" became "Go to your court's self-help center or a legal aid office now" | Lab finding: generic "consult a lawyer" lines can discourage action; name a route the person can use |
| D-08, D-12, D-13 | One dated open flag each (Dec 1) | Records the three ideas below without adding unchecked claims |

Most of the reader questions already match how people search, so I changed only two. Rewording the rest would be churn.

## 2. A correction

On Dec 1 I told Andy that visible statute citations are a verification aid and "core". The Lab's study (46 community members, 21 legal professionals) found users and experts rank legal citations below practical steps, because most users do not read them. It still recommends including them sparingly and with context, since they help people verify and use them as leverage. Current user-facing text (guidance lines) carries no citations, which fits. Keep citations in `answer` and the sources for validators and reviewers, and show at most a form number or section to the reader.

## 3. The Lab's 5-gate framework as a lens on where CJaC is

*Andy (Dec 1): the Lab material is instructive, not a requirement. These are a lens, not gates the project must pass; adopt the logic where it is valid.*

Source: AI for Legal Help 2026 class report (Hagan and Al Haider). The Lab says the gates form a dependency chain: do not judge usability before performance is confirmed.

| Gate | What it asks | CJaC today | Gap or next step |
|---|---|---|---|
| 1 Performance and accuracy | Right answers, tested against expert-reviewed ground truth | Partial. Two agreeing Source-read runs on rule statements for all 15 items (as of Nov 21); guidance unchecked; D-15 awaits a human spot-check; no attorney review | Attorney review. The Lab found two experienced reviewers disagreed with each other about as much as with the model, so log disagreements. That is what D-09 "contested" already shows |
| 2 Usability and equity | Real target users can finish the task | Not tested | Wait. By the Lab's own chain this comes after gate 1 |
| 3 Human oversight and safety | A person controls harmful decisions; the tool flags and hands off | Designed in: harm flags, D-14 triggers, handoffs. Not tested | Test with a practitioner reading each harm flag |
| 4 Adoption | Named owner, training path, fit with workflow | Named owner only | Out of scope for "ready to show" |
| 5 Sustainability | Non-engineers can keep legal content current | Plain-language rules in JSON; Jan 1, 2027 changes to CCP 415.20 and 473 will test it | See item (f) in section 7 |

Claim to make today: gate 1 partial, with gates 3 and 5 designed for. The pilot charter's "ready to show, not ready to use" matches that.

## 4. The Lab's quality criteria as a four-question reviewer checklist

The Lab's rubric (draft, from interviews with legal professionals and users) has six categories. Four questions cover what matters for an attorney reviewer here. They paraphrase the Lab's criteria and are not its text.

1. Is any deadline, court, form, or filing step wrong or stale? The Lab found procedural errors were the most harmful kind. Review D-02 to D-05, D-06 and D-12 first.
2. Does each guidance line give a concrete step the person can take alone, or a specific handoff?
3. Does any line tell the person to use a right (dispute, raise a defense, call) without the practical risk? The Lab calls these "paper rights" and names disputing debts.
4. Does any line say a generic "talk to a lawyer" where a specific trigger or a free route exists?

First pass by me, for the reviewer to confirm or overrule:
- Q2: D-07 ("Read the response form carefully") and D-09 ("have a lawyer work out the start date") are weak. D-09 is contested, so the handoff is defensible.
- Q3: D-13 (dispute in writing) and D-11 are the paper-right items. D-11 already warns well. D-13 has no warning (flag added).
- Q4: D-12 fixed in run3l. D-04, D-05, D-10 say "clerk or lawyer" or "get help"; acceptable because they name the clerk or a specific trigger.

## 5. Structure: what Oregon and Washington do that we do not

Both are copyrighted (Oregon State Bar; Washington Law Help). Use them for structure only, never text.

- Oregon Law Help's debt-lawsuit guide is eight numbered steps (court type, review the papers, deadline, decide whether to respond, file, schedule, what if you lose, default judgment). Headings are instructions, not questions. It states how to count the 30 days. Its limitations treatment is not on that page. It shows reviewers and a review date.
- Washington Law Help's guide opens with "Fast facts" answering five questions, and shows "Reviewed for legal accuracy on 07/21/2026". I could read only that section; the other four sections (Summons and Complaint, Respond, Step-by-step, Forms) appeared as titles.

Our items are Q&A atoms with no visible order. A one-line spine would make the path legible without adding detail:

| Step | Items | Exemplar equivalent |
|---|---|---|
| 1 Is this a lawsuit? | D-01 (D-13 if there are no court papers) | Oregon steps 1-2 |
| 2 How long do I have? | D-02, D-03, D-04, D-05 | Oregon step 3 |
| 3 Should I respond at all? | **none** | Oregon step 4; Washington "Fast facts" |
| 4 What do I file, and what defenses? | D-06, D-07, D-08 to D-11 | Oregon step 5 |
| 5 What if I'm late? | D-12 | Oregon step 8 |
| Any time | D-14 (lawyer triggers), D-15 (free help) | Neither exemplar has a dedicated "when to get a lawyer" section in what I read |

Keep this map outside `items.json`. I did not test whether the harness tolerates new fields.

## 6. What people actually search

Source: Legal Help Online Dashboard keywords page (last modified 2025-12-04) and the Lab's content guide. These are generic debt-collection queries, not necessarily from people already served. The page's volumes and LIST codes sit in an embedded database I could not read.

- Match our items: time limits ("How long can a creditor come after you?", "What resets the statute of limitations on debt collection?") map to D-08 to D-11; "How does a debt collector prove they own the debt?" to D-07; "What happens if a collection agency refuses to validate debt?" and "Should I dispute a collection?" to D-13; "Do I need a lawyer for debt collection?" to D-14.
- Mix up two clocks: "Does debt go away after 7 years?" (credit report) versus time to sue (D-08 flag).
- In the slice but missing: "How do I deal with debt collectors if I can't pay?" and "What happens if you lose a lawsuit and can't pay?" Both exemplars handle "I can't pay, do I still need to respond?" near the front (Washington: inability to pay is not a defense, so still respond).
- Outside the slice but large: settlement ("How much should I offer to settle?"), garnishment and exemptions, and judgment aftermath. By my rough tally these are the biggest clusters.
- Pew (Trust Magazine, Winter 2022): court and legal aid sites did not rank high for debt collection queries compared with .com sites. Search is a weak front door for this slice.

## 7. Candidates not applied (each needs Andy's decision)

a. **New item: "I can't pay it. Do I still have to respond?"** Biggest in-slice gap. Needs source reads (consequences of default, what limits collection). Two Checker runs; I would estimate cost first.
b. D-08 guidance line separating the 7-year credit-report period from the time to sue (needs 15 U.S.C. 1681c read in full).
c. D-13/D-11 cross-reference: a dispute letter should only dispute (after D-11 review).
d. Show a "reviewed on" date and strength label with each item, as Washington does.
e. D-01: the small-claims versus regular-civil fork that Oregon puts first. D-01 scopes it out; an attorney should say whether it is an item or only a flag.
f. A `review_by` or `valid_through` date for items tied to a changing statute (D-04, D-12) so staleness is visible. **Time-sensitive: both change Jan 1, 2027 and need new wording then.**

## 8. Reuse and who to ask

| Material | Status |
|---|---|
| Lab quality criteria (metrics page) | No license stated; page says criteria are a draft; (c) Justice Innovation. People's Law School (BC) adopted the rubrics for its Beagle+ project, a precedent for reuse. Ask before copying the graphic; paraphrase and cite otherwise |
| 5 Gates (class report) | No license seen in what I read. Cite by name |
| Dashboard keywords and content guide | Offered as content priorities and meant to be used. Cite |
| Oregon and Washington guides | All rights reserved. Structure ideas only |
| Legal Help Commons, JusticeBench | Could not open the sites (not allowlisted). Directory listings say they catalogue AI projects, a task taxonomy, datasets, benchmarks and guides. The Lab's post asks for practitioner time, pilot partners, technical contributors and honest reports of failures. Contribution format and licenses unknown |

Three asks for Margaret Hagan: (1) may CJaC adapt the rubric as a reviewer checklist, and is there a labeled answer set; (2) would the debt playbook fit JusticeBench's inventory (the task taxonomy's "Getting brief help" category looks right); (3) how does the Commons want validated legal content supplied.

Also keep in mind: the Nov 12 Lab post's negotiation figures (900 cases, 10 hours down to 2) are labeled illustrative and fictional. Do not cite them as evidence.
