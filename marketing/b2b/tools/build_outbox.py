"""Build marketing/b2b/outbox.json from leads.csv + emails.md, with the founder story added."""
import csv, json, re, sys
from pathlib import Path
B = Path(__file__).resolve().parent.parent
md = (B / "emails.md").read_text()
SEG = {"caterer": "1", "venue": "2", "planner": "3", "cafe": "4", "eco_restaurant": "5", "food_truck": "6", "campus": "7"}
STORY = ("Some background: my friend Victor and I started Bambi's right out of high school. "
         "The idea came from a bamboo toothbrush my uncle brought back from Japan. We raised about "
         "$10,000 to launch in August 2025, The Jewish Link wrote about us, and it's still just the two "
         "of us, so you'd be dealing with me directly.")
SIG = "Jonathan Serur\nCo-founder, Bambi's\nbambis.store · hello@bambis.store"
tpl = {}
for m in re.finditer(r"^## (\d)\. .*?\n(.*?)(?=^## |\Z)", md, re.S | re.M):
    num, block = m.group(1), m.group(2)
    subj = re.search(r"\*\*Subject:\*\* (.+)", block).group(1).strip()
    body = re.search(r"(Hi \{name\} team,.*?)\nJonathan\nBambi's", block, re.S).group(1).strip()
    tpl[num] = (subj, body)
first = {}
for line in md.splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) >= 6 and c[0].isdigit():
        first[c[0]] = c[-1]
out = []
for r in csv.DictReader(open(B / "leads.csv")):
    if "@" not in r["contact"]:
        continue
    subj, body = tpl[SEG[r["segment"]]]
    paras = body.replace("{name}", r["name"]).split("\n\n")
    fl = first.get(r["rank"])
    paras = [p for p in paras if p != "{first_line}"] if not fl else [fl if p == "{first_line}" else p for p in paras]
    paras = [re.sub(r"My co-founder and I started it at 17 in NYC\. ", "", p) for p in paras]
    i = next(k for k, p in enumerate(paras) if p.startswith("I'm Jonathan"))
    paras.insert(i + 1, STORY)
    out.append({"rank": int(r["rank"]), "tier": r["tier"], "name": r["name"], "to": r["contact"].strip(),
                "subject": subj.replace("{name}", r["name"]), "body": "\n\n".join(paras) + "\n\n" + SIG})
json.dump(out, open(B / "outbox.json", "w"), indent=1)
print(len(out), "messages"); print("---\n" + out[0]["subject"] + "\n\n" + out[0]["body"])
