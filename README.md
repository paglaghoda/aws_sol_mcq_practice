# AWS Solutions Architect – 500 MCQ practice (CSE3016)

500 multiple-choice questions in the style of the **AWS Certified Solutions Architect – Associate (SAA-C03)** exam, covering the CSE3016 CAT 1 syllabus (sessions 1–13).

## How to practise

- **Quick quiz in the browser:** open [`index.html`](index.html), either after downloading the repo or through GitHub Pages (Settings → Pages → deploy from `main`). It works offline too.
  - Filter by chapter, difficulty and question type.
  - **Practice mode:** tap an option and it's checked instantly, turning green or red with the explanation. For "Choose TWO" questions, the check happens after your second pick.
  - **Swipe the card** left for the next question and right to go back, like Tinder. On a computer you can drag the card or use the ← → keys.
  - Works on phone and desktop, with a dark theme that follows your device setting (toggle with the moon button).
  - **Exam mode** gives 2 minutes per question, like 65 questions in 130 minutes, and shows results at the end.
  - Retry the ones you got wrong. Your progress is saved in your browser.
- **Read on GitHub:** each chapter file below lists its questions with the answer hidden under **Show answer**.

## Cloud Practitioner (CSE3015)

A separate practice site with **200 CLF-C02-style questions** (50 easy, 50 medium, 50 medium–hard, 50 hard) is in [`clf/`](clf/). With GitHub Pages on, it has its own address: `https://paglaghoda.github.io/aws_sol_mcq_practice/clf/`. The Solutions Architect site stays at `https://paglaghoda.github.io/aws_sol_mcq_practice/`.

## What's inside

| # | Chapter | Sessions | Questions |
|:-:|---|:-:|:-:|
| 1 | [Cloud foundations and global infrastructure](chapters/01-cloud-foundations-and-global-infrastructure.md) | 1–2 | 70 |
| 2 | [Well-Architected and shared responsibility](chapters/02-well-architected-and-shared-responsibility.md) | 3–4 | 70 |
| 3 | [Identity and access management (IAM)](chapters/03-identity-and-access-management-iam.md) | 5–7 | 120 |
| 4 | [Compute: EC2 and containers](chapters/04-compute-ec2-and-containers.md) | 8–10 | 120 |
| 5 | [Storage: S3, Glacier, EBS and EFS](chapters/05-storage-s3-glacier-ebs-and-efs.md) | 11–13 | 120 |

| Difficulty | Count | | Question type | Count |
|---|:-:|---|---|:-:|
| Easy | 167 | | Scenario | 162 |
| Medium | 167 | | Direct | 214 |
| Hard | 166 | | Tricky | 76 |
| | | | Calculation | 48 |

- **Scenario:** a short story ending in "which solution BEST meets these requirements?"
- **Direct:** recall of a fact or definition.
- **Tricky:** questions built around common exam traps and distractors.
- **Calculation:** cost, capacity, availability, IOPS and transfer-time maths. Prices are given in the question, so the answers don't depend on today's price list.
- Some questions say **"Choose TWO"**, as on the real exam.

## Files

| Path | What it is |
|---|---|
| `index.html` | The practice app (single file, no build step) |
| `questions.js` / `questions.json` | The question bank (JS for the app, JSON for anything else) |
| `chapters/*.md` | Readable question lists with hidden answers |
| `src/` | Python source for the questions. Run `python3 src/build.py .` to regenerate the files |

## Notes

- Facts were checked as of December 2026. Where AWS has changed something since the exam was written, the explanation says what the exam expects. Examples: the S3 maximum object size (now 50 TB), the larger gp3 limits, and Snowball availability.
- These are practice questions written for study. They are not real exam questions.
