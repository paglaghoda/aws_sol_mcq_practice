import json, random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qlib, ch1, ch2, ch3, ch4, ch5, ch6  # noqa
OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
CHAPTERS = {"1": "Cloud computing foundations", "2": "Deployment models, CAF and service models",
            "3": "AWS global infrastructure", "4": "Compute: EC2, Beanstalk and Lambda",
            "5": "Storage: EBS, S3, Glacier, EFS and hybrid", "A": "Security, networking, billing and support"}
SESSIONS = {1: "Cloud computing and characteristics", 2: "Access methods and shared responsibility",
            3: "Deployment models and AWS CAF", 4: "IaaS, PaaS and SaaS", 5: "Global infrastructure",
            6: "Compute and launching EC2", 7: "Instance families and pricing", 8: "Elastic Beanstalk and Lambda",
            9: "Amazon EBS and AWS Backup", 10: "Amazon S3 and storage classes", 11: "Glacier, EFS, FSx and Storage Gateway",
            12: "Security and IAM", 13: "Networking, databases and monitoring", 14: "Billing, pricing and support"}
DIFF = {"E": "easy", "M": "medium", "MH": "medium-hard", "H": "hard"}
out, cnt = [], {}
for q in qlib.BANK:
    c = q["chapter"]; cnt[c] = cnt.get(c, 0) + 1
    qid = f"CLF-{c}{cnt[c]:03d}"
    rng = random.Random(qid); idx = list(range(len(q["options"]))); rng.shuffle(idx)
    out.append(dict(id=qid, chapter=c, session=q["session"], difficulty=DIFF[q["difficulty"]], type=q["type"],
                    question=q["question"], options=[q["options"][i] for i in idx],
                    answer=sorted(idx.index(i) for i in range(q["k"])), explanation=q["explanation"]))
os.makedirs(f"{OUT}/chapters", exist_ok=True)
meta = dict(chapters=CHAPTERS, sessions=SESSIONS, difficulties=["easy", "medium", "medium-hard", "hard"])
json.dump(dict(meta=meta, questions=out), open(f"{OUT}/questions.json", "w"), indent=1, ensure_ascii=False)
with open(f"{OUT}/questions.js", "w") as f:
    f.write("window.QBANK = "); json.dump(dict(meta=meta, questions=out), f, ensure_ascii=False); f.write(";\n")
L = "ABCDE"
names = {"1": "01-cloud-computing-foundations", "2": "02-deployment-caf-service-models", "3": "03-global-infrastructure",
         "4": "04-compute-ec2-beanstalk-lambda", "5": "05-storage", "A": "06-security-networking-billing"}
for c, title in CHAPTERS.items():
    qs = [q for q in out if q["chapter"] == c]
    lines = [f"# {'Appendix' if c == 'A' else 'Chapter ' + c}: {title}", "", f"{len(qs)} questions. Click **Show answer** to check yourself.", ""]
    for d in meta["difficulties"]:
        sub = [q for q in qs if q["difficulty"] == d]
        if not sub: continue
        lines += [f"## {d.replace('-', ' ').capitalize()}", ""]
        for q in sub:
            lines += [f"### {q['id']} · {q['type']} · {SESSIONS[q['session']]}", "", q["question"], ""]
            lines += [f"- **{L[i]}.** {o}" for i, o in enumerate(q["options"])] + [""]
            lines.append(f"<details><summary>Show answer</summary>\n\n**Answer: {', '.join(L[i] for i in q['answer'])}**\n\n{q['explanation']}\n\n</details>\n")
    open(f"{OUT}/chapters/{names[c]}.md", "w").write("\n".join(lines))
from collections import Counter
print(len(out), Counter(q["difficulty"] for q in out), "answer pos:", Counter(a for q in out for a in q["answer"]))
