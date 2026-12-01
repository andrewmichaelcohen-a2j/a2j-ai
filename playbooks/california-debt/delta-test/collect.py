#!/usr/bin/env python3
"""Guided runner for one delta-test item. Mac only (uses pbcopy / pbpaste).

Usage (from anywhere):
  python3 ~/Developer/a2j-ai/playbooks/california-debt/delta-test/collect.py D-05

It puts each prompt on your clipboard, saves each answer you copy, builds the
blind grader prompt (answers shuffled into A-D), and reveals which letter was
which only at the end. Everything is saved in delta-test/runs/<item>/ .
"""
import os, re, random, subprocess, sys, time, json

HERE = os.path.dirname(os.path.abspath(__file__))

def set_clip(text):
    subprocess.run(["pbcopy"], input=text.encode("utf-8"), check=True)

def get_clip():
    return subprocess.run(["pbpaste"], capture_output=True, check=True).stdout.decode("utf-8")

def blocks(path):
    t = open(path, encoding="utf-8").read()
    return re.findall(r"```\n(.*?)\n```", t, flags=re.S)

def wait(msg):
    input("\n" + msg + "\n   → Press Enter when done. ")

def grab(label, seen, banned):
    while True:
        wait(f"Copy the {label} answer: click the copy icon under that answer in Claude.")
        a = get_clip().strip()
        if len(a) < 200:
            print("   That looks too short to be a full answer. Copy again."); continue
        if any(a == b.strip() for b in banned):
            print("   That is the prompt, not the answer. Copy the answer."); continue
        if a in seen:
            print("   That is the same text as an answer you already saved. Copy the right one."); continue
        return a

def main():
    if len(sys.argv) < 2 or not re.fullmatch(r"D-\d\d", sys.argv[1]):
        sys.exit("Usage: python3 collect.py D-05")
    item = sys.argv[1]
    packet = os.path.join(HERE, "packets", item + ".md")
    if not os.path.exists(packet):
        sys.exit("No packet for " + item)
    q, p_prompt, grader = blocks(packet)[:3]
    out = os.path.join(HERE, "runs", item)
    os.makedirs(out, exist_ok=True)
    start = time.time()
    print(f"\n=== {item}. About 25 minutes. Clock started. ===")
    print("Settings: one model and one effort setting (Medium or High) for all four answer chats; a different model for the grader.")
    print("          Use claude.ai in Chrome, from the main New button, Memory OFF (or a ghost/incognito chat). Every chat is a NEW chat.")
    print("          There is no web search switch in current Claude: it searches when it decides to. We record whether it did.")

    set_clip(q)
    wait("STEP 1 of 5. The QUESTION is on your clipboard.\n   Open THREE new chats (B1, B2, B3). Paste the question into each, add nothing, send.")
    set_clip(p_prompt)
    wait("STEP 2 of 5. The PLAYBOOK PROMPT is on your clipboard.\n   Open ONE new chat (P), same model, search on. Paste it, send.")
    print("\nSTEP 3 of 5. Wait until all four answers have finished, then save them one at a time.")
    answers, seen, searched = {}, set(), {}
    for label in ("B1", "B2", "B3", "P"):
        a = grab(label, seen, [q, p_prompt, grader])
        answers[label] = a; seen.add(a)
        open(os.path.join(out, label + ".txt"), "w", encoding="utf-8").write(a)
        print(f"   Saved {label} ({len(a.split())} words).")
        r = input("   Did that chat search the web (a 'searched' note or source links)? y/n, then Enter: ").strip().lower()
        searched[label] = "yes" if r.startswith("y") else "no"

    json.dump(searched, open(os.path.join(out, "searched.json"), "w"))
    order = ["P", "B1", "B2", "B3"]
    random.Random(f"cjac-delta-{item}").shuffle(order)
    mapping = dict(zip("ABCD", order))
    json.dump(mapping, open(os.path.join(out, "key.json"), "w"))
    gp = grader
    for letter in "ABCD":
        gp = gp.replace(f"[PASTE ANSWER {letter}]", answers[mapping[letter]])
    assert "[PASTE ANSWER" not in gp
    gp = "Do not search the web or use any outside source. Use only the text in this message.\n\n" + gp
    open(os.path.join(out, "grader-prompt.txt"), "w", encoding="utf-8").write(gp)
    blind = "\n\n".join(f"## Answer {l}\n\n{answers[mapping[l]]}" for l in "ABCD")
    open(os.path.join(out, "answers-blind.md"), "w", encoding="utf-8").write(blind)
    set_clip(gp)
    wait("STEP 4 of 5. The finished, BLIND GRADER PROMPT is on your clipboard.\n   Open a new chat on the GRADER model, web search OFF. Paste it and send.\n   While it runs, you can read the four answers (letters only) in:\n   " + os.path.join(out, "answers-blind.md"))
    g = grab("GRADER", set(), [gp])
    open(os.path.join(out, "grader-output.txt"), "w", encoding="utf-8").write(g)
    print("   Saved the grader's answer.")

    mins = round((time.time() - start) / 60)
    wait("STEP 5 of 5. Read the grader's table and the four answers first. THEN reveal which letter was the playbook.")
    print("\nReveal: " + ", ".join(f"{l} = {mapping[l]}" for l in "ABCD"))
    print("(P = playbook answer; B1, B2, B3 = the three baseline answers.)")
    print("Searched the web: " + ", ".join(f"{k} {v}" for k, v in searched.items()))
    print(f"\nTime on this item: about {mins} minutes.")
    print("Now fill in your row of the record sheet: score for P, scores for B1/B2/B3, worse-off yes/no, minutes, decision.")
    print("Everything is saved in: " + out)

if __name__ == "__main__":
    main()
