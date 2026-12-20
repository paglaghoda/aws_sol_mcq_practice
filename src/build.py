"""Builds questions.json, questions.js and chapter markdown files from the question source."""
import json, random, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import qlib, ch1, ch2, ch3, ch4, ch5  # noqa: F401  (modules register questions)

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
CHAPTERS = {
    1: "Cloud foundations and global infrastructure",
    2: "Well-Architected and shared responsibility",
    3: "Identity and access management (IAM)",
    4: "Compute: EC2 and containers",
    5: "Storage: S3, Glacier, EBS and EFS",
}
SESSIONS = {
    1: "Course intro and Cloud Practitioner recap", 2: "AWS global infrastructure",
    3: "Well-Architected Framework", 4: "Shared responsibility model",
    5: "IAM users, groups and policies", 6: "IAM roles and policy evaluation",
    7: "IAM best practices and Organizations", 8: "EC2, AMIs and Elastic IP",
    9: "Instance types, pricing and placement", 10: "Containers and Elastic Beanstalk",
    11: "Amazon S3", 12: "S3 classes, lifecycle and data transfer", 13: "Amazon EBS and Amazon EFS",
}
DIFF = {"E": "easy", "M": "medium", "H": "hard"}

out = []
counters = {}
for q in qlib.BANK:
    c = q["chapter"]
    counters[c] = counters.get(c, 0) + 1
    qid = f"C{c}-{counters[c]:03d}"
    rng = random.Random(qid)
    idx = list(range(len(q["options"])))
    rng.shuffle(idx)
    opts = [q["options"][i] for i in idx]
    answer = sorted(idx.index(i) for i in range(q["k"]))
    out.append(dict(id=qid, chapter=c, session=q["session"], difficulty=DIFF[q["difficulty"]],
                    type=q["type"], question=q["question"], options=opts, answer=answer,
                    explanation=q["explanation"]))

os.makedirs(f"{OUT}/chapters", exist_ok=True)
meta = dict(chapters=CHAPTERS, sessions=SESSIONS)
with open(f"{OUT}/questions.json", "w") as f:
    json.dump(dict(meta=meta, questions=out), f, indent=1, ensure_ascii=False)
with open(f"{OUT}/questions.js", "w") as f:
    f.write("window.QBANK = ")
    json.dump(dict(meta=meta, questions=out), f, ensure_ascii=False)
    f.write(";\n")

L = "ABCDE"
for c, title in CHAPTERS.items():
    qs = [q for q in out if q["chapter"] == c]
    lines = [f"# Chapter {c}: {title}", "",
             f"{len(qs)} questions. Click **Show answer** to check yourself.", ""]
    for d in ("easy", "medium", "hard"):
        lines += [f"## {d.capitalize()}", ""]
        for q in [q for q in qs if q["difficulty"] == d]:
            lines.append(f"### {q['id']} · {q['type']} · session {q['session']}")
            lines.append("")
            lines.append(q["question"])
            lines.append("")
            for i, o in enumerate(q["options"]):
                lines.append(f"- **{L[i]}.** {o}")
            lines.append("")
            ans = ", ".join(L[i] for i in q["answer"])
            lines.append(f"<details><summary>Show answer</summary>\n\n**Answer: {ans}**\n\n{q['explanation']}\n\n</details>")
            lines.append("")
    fname = f"{OUT}/chapters/{c:02d}-" + title.lower().replace(":", "").replace(",", "").replace("(", "").replace(")", "").replace(" ", "-") + ".md"
    with open(fname, "w") as f:
        f.write("\n".join(lines))

from collections import Counter
print(len(out), Counter(q["difficulty"] for q in out))
print("answer positions:", Counter(a for q in out for a in q["answer"]))
