# AWS Cloud Practitioner – 200 MCQ practice (CSE3015)

200 multiple-choice questions in the style of the **AWS Certified Cloud Practitioner (CLF-C02)** exam, covering CSE3015 sessions 1–11 plus the rest of the CLF-C02 exam (security, networking and databases, billing and support).

**Open the app:** [`index.html`](index.html). With GitHub Pages on, it's at `https://paglaghoda.github.io/aws_sol_mcq_practice/clf/`.

| Difficulty | Questions |
|---|:-:|
| Easy | 50 |
| Medium | 50 |
| Medium–hard | 50 |
| Hard | 50 |

| # | Chapter | Questions |
|:-:|---|:-:|
| 1 | [Cloud computing foundations](chapters/01-cloud-computing-foundations.md) (sessions 1–2) | 30 |
| 2 | [Deployment models, CAF and service models](chapters/02-deployment-caf-service-models.md) (sessions 3–4) | 25 |
| 3 | [AWS global infrastructure](chapters/03-global-infrastructure.md) (session 5) | 20 |
| 4 | [Compute: EC2, Beanstalk and Lambda](chapters/04-compute-ec2-beanstalk-lambda.md) (sessions 6–8) | 45 |
| 5 | [Storage: EBS, S3, Glacier, EFS and hybrid](chapters/05-storage.md) (sessions 9–11) | 45 |
| A | [Security, networking, billing and support](chapters/06-security-networking-billing.md) (rest of CLF-C02) | 35 |

- **Question types, as on the real exam:** "Which AWS service…" recall, short scenarios, tricky look-alikes (for example CloudTrail vs CloudWatch, EFS vs FSx) and simple cost calculations. Some questions say "(Select TWO.)".
- **Tap an option to check it.** Swipe left for the next question and right to go back.
- **Exam mode** matches the CSE3015 exam: 50 questions in 30 minutes (36 seconds each), with results at the end. Choosing Exam mode sets the count to 50 automatically.
- **Support plans:** questions use the plan names CLF-C02 tests (Basic, Developer, Business, Enterprise On-Ramp, Enterprise). The explanations note that AWS is moving to Business Support+ from January 2027.
- **Regenerating:** `python3 clf/src/build.py clf` rebuilds `questions.js`, `questions.json` and the chapter files.
