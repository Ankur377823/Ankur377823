<div align="center">

<picture><source media="(max-width: 600px)" srcset="assets/hero-phone.webp"><img src="assets/hero.webp" width="100%" alt="Ankur Kumar Singh. I build AI products people rely on. Backend and AI security engineer. NIT Calicut, class of 2027."></picture>

<a href="https://portfolio-puce-nine-11.vercel.app/"><img src="assets/btn-portfolio.webp" height="44" alt="Portfolio"></a>
<a href="https://portfolio-puce-nine-11.vercel.app/assets/resume.pdf"><img src="assets/btn-resume.webp" height="44" alt="Resume"></a>
<a href="https://www.linkedin.com/in/ankur-singh0112/"><img src="assets/btn-linkedin.webp" height="44" alt="LinkedIn"></a>
<a href="https://leetcode.com/u/Ankur_rajput123/"><img src="assets/btn-leetcode.webp" height="44" alt="LeetCode"></a>
<a href="https://www.kaggle.com/ankur2006"><img src="assets/btn-kaggle.webp" height="44" alt="Kaggle"></a>
<a href="mailto:ankurrajput7050@gmail.com"><img src="assets/btn-email.webp" height="44" alt="Email"></a>

</div>

## At a glance

<picture><source media="(max-width: 600px)" srcset="assets/glance-phone.webp"><img src="assets/glance.webp" width="100%" alt="1,000+ job applications sent by Job Bot. 82% less server memory in SmartRoad. 430+ automated tests across six projects. 800+ LeetCode problems solved."></picture>

> [!NOTE]
> **Open to backend and applied AI roles from 2027.**<br>
> **Based in:** India · **Graduating:** 2027, NIT Calicut · **Latest role:** Software Engineering Intern at Wingback, 2026<br>
> **Contact:** [Email](mailto:ankurrajput7050@gmail.com) · [LinkedIn](https://www.linkedin.com/in/ankur-singh0112/) · [Resume (PDF)](https://portfolio-puce-nine-11.vercel.app/assets/resume.pdf)

## Products

<a href="https://20-219-138-38.sslip.io"><img src="assets/jobbot.webp" width="408" alt="Job Bot. Applies to jobs and emails recruiters every day. 1,000+ applications, 600+ recruiter emails."></a>
<a href="https://github.com/Ankur377823/Smart-Road-Audit"><img src="assets/smartroad.webp" width="408" alt="SmartRoad Audit. Finds road risks and potholes from a phone. Server memory cut from 500 MB to 90 MB."></a>
<a href="https://github.com/Ankur377823/ControlPlane-AI"><img src="assets/controlplane-findings.webp" width="408" alt="ControlPlane AI. Checks AI agent actions before they run. 163 automated tests."></a>
<a href="https://github.com/Ankur377823/medication-reconciliation-service"><img src="assets/medication.webp" width="408" alt="MedRec. Finds conflicts across patient medicine lists."></a>

**Open the live apps:** [Job Bot](https://20-219-138-38.sslip.io) · [SmartRoad](https://smart-road-audit-1.onrender.com/) · [ControlPlane](https://controlplane-ai-utso.onrender.com/) · [MedRec](https://medication-reconciliation-service-1-y257.onrender.com/) · [Escalation Check](https://rideops-escalation-check.vercel.app) · [Botpress Scanner](https://botpress-connector-29gl.onrender.com/)<br>
<sub>Some run on a free tier, so the first visit can take up to a minute.</sub>

## Experience

**Software Engineering Intern, Wingback**<br>
AI security platform · June to November 2026

- Built the Databricks Unity Gateway integration end to end, so Databricks can allow or block LLM traffic
- Added 5 LLM providers to the AI gateway, including DeepSeek, Kimi and xAI Grok
- Extended policy enforcement to 6 AI coding agents, including Copilot, Cursor and Codex
- Shipped a 9-part pipeline that tracks which skills AI agents load, from sensor to UI
- Built the endpoint agent's end-to-end test suite, with CI

## Case studies

Click a project to see the problem, the approach and the result.

<details>
<summary><b>Job Bot: finds jobs, applies and emails recruiters</b></summary>

<img src="assets/tech/python.svg" height="22" alt="python"> <img src="assets/tech/fastapi.svg" height="22" alt="fastapi"> <img src="assets/tech/postgresql.svg" height="22" alt="postgresql"> <img src="assets/tech/gemini.svg" height="22" alt="gemini"> <img src="assets/tech/gmail-api.svg" height="22" alt="gmail api"> <img src="assets/tech/chrome-extension.svg" height="22" alt="chrome extension"> <img src="assets/tech/docker.svg" height="22" alt="docker"> <img src="assets/tech/azure.svg" height="22" alt="azure">

**[Open the live app](https://20-219-138-38.sslip.io)**

**Problem.** Applying for jobs means filling in the same forms again and again, and every form asks slightly different questions.

**Approach.** A Chrome extension works inside the user's own browser, while a FastAPI server decides every step. Gemini reads each form and suggests answers.

| Result | |
|:--|--:|
| Applications sent | **1,000+** |
| Recruiter emails sent | **600+** |

**What broke in production, and how I fixed it**

| What happened | Cause | Fix |
|:--|:--|:--|
| Every AI request failed after a routine rebuild | A new Gemini SDK used an API where my model names didn't exist | Pinned the version, added fallback models, and made failures pause the job |
| A network message overwrote a database file | Threads shared one Gmail connection and closed it twice | One connection per thread, automatic repair and daily backups |
| The AI kept typing "Negotiable" into a number field | The model never saw the field's type or error message | Every step now sends the type, limits and error |

</details>

<details>
<summary><b>SmartRoad Audit: road safety checks from a phone</b></summary>

<img src="assets/tech/python.svg" height="22" alt="python"> <img src="assets/tech/fastapi.svg" height="22" alt="fastapi"> <img src="assets/tech/postgresql.svg" height="22" alt="postgresql"> <img src="assets/tech/react.svg" height="22" alt="react"> <img src="assets/tech/yolo.svg" height="22" alt="yolo"> <img src="assets/tech/onnx-runtime.svg" height="22" alt="onnx runtime"> <img src="assets/tech/docker.svg" height="22" alt="docker">

**[Code](https://github.com/Ankur377823/Smart-Road-Audit)** · **[Live app](https://smart-road-audit-1.onrender.com/)**

**Problem.** The first version ran the pothole model on the server, which was too heavy for a small machine.

**Approach.** I moved the model into the phone's browser with ONNX Runtime Web, so the server only handles data.

| | Before | After |
|:--|--:|--:|
| Server memory | about 500 MB | **about 90 MB** |
| Where the model runs | server | **phone browser** |

- Grades each pothole against Indian Roads Congress standards, so the output is a repair priority
- Splits roads into segments, scores their risk and builds the audit checklist
- Camera video never leaves the phone

</details>

<details>
<summary><b>ControlPlane AI: safety checks for AI agents</b></summary>

<img src="assets/tech/python.svg" height="22" alt="python"> <img src="assets/tech/fastapi.svg" height="22" alt="fastapi"> <img src="assets/tech/postgresql.svg" height="22" alt="postgresql"> <img src="assets/tech/react.svg" height="22" alt="react"> <img src="assets/tech/tailwind-css.svg" height="22" alt="tailwind css"> <img src="assets/tech/docker.svg" height="22" alt="docker"> <img src="assets/tech/pytest.svg" height="22" alt="pytest">

**[Code](https://github.com/Ankur377823/ControlPlane-AI)** · **[Live app](https://controlplane-ai-utso.onrender.com/)**

**Problem.** AI agents can delete files, send emails or move money. One bad prompt can trigger real damage.

**Approach.** Every prompt and tool call passes through a check before it runs.

1. Strips hidden characters used to sneak past filters
2. Looks for card numbers, secrets and known attack patterns
3. Rates each tool call as low, medium, high or critical risk
4. Sends high-risk actions to a person for approval
5. Records every decision in a tamper-evident log

**Result.** 163 automated tests, with a built-in scanner that attacks chatbots to find weak spots.

</details>

<details>
<summary><b>IT Ticket Assistant: fixes backed by past tickets</b></summary>

<img src="assets/tech/python.svg" height="22" alt="python"> <img src="assets/tech/openai.svg" height="22" alt="openai"> <img src="assets/tech/fastapi.svg" height="22" alt="fastapi"> <img src="assets/tech/sqlite.svg" height="22" alt="sqlite"> <img src="assets/tech/pytest.svg" height="22" alt="pytest"> <img src="assets/tech/render.svg" height="22" alt="render">

**[Code](https://github.com/Ankur377823/it-ticket-assistant)** · HCLTech Future Ready AI Engineer Hackathon

**Problem.** Support teams solve the same issues repeatedly, and a plain chatbot can invent a fix that sounds right but isn't.

**Approach.** Searches 900 past tickets by keyword and meaning, then recommends a fix only when a resolved ticket proves it. Every quote is checked word for word, and personal data is hidden before any AI call.

| Measured on synthetic tickets | Result |
|:--|--:|
| Correct match in the top 5 results | **96.2%** of 900 tickets |
| Top result correct after re-ranking | **97%** of 60 tickets, up from 80% |
| Asks a question when the ticket is vague | **10 of 10** tickets |
| Hands off when no evidence exists | 12 of 20 tickets, the main weakness |

</details>

<details>
<summary><b>Hybrid RAG Search: document answers you can check</b></summary>

<img src="assets/tech/python.svg" height="22" alt="python"> <img src="assets/tech/fastapi.svg" height="22" alt="fastapi"> <img src="assets/tech/postgresql.svg" height="22" alt="postgresql"> <img src="assets/tech/openai.svg" height="22" alt="openai"> <img src="assets/tech/docker.svg" height="22" alt="docker"> <img src="assets/tech/github-actions.svg" height="22" alt="github actions">

**[Code](https://github.com/Ankur377823/hybrid-rag-search)**

**Problem.** Document chatbots often give confident answers that the documents don't support.

**Approach.**

1. Searches by meaning and by exact keywords, then merges both lists
2. Re-ranks 40 candidates and keeps the best 5
3. Writes an answer where every claim points to its source
4. Asks a second model whether each source really supports the claim
5. Says "I don't know" when confidence is too low

**Result.** 71 tests with 83% coverage, strict type checks, and separate data for every user.

</details>

<details>
<summary><b>Escalation Check: fewer wasted engineering trips</b></summary>

<img src="assets/tech/python.svg" height="22" alt="python"> <img src="assets/tech/fastapi.svg" height="22" alt="fastapi"> <img src="assets/tech/pandas.svg" height="22" alt="pandas"> <img src="assets/tech/sqlite.svg" height="22" alt="sqlite"> <img src="assets/tech/nextjs.svg" height="22" alt="nextjs"> <img src="assets/tech/typescript.svg" height="22" alt="typescript"> <img src="assets/tech/tailwind-css.svg" height="22" alt="tailwind css">

**[Code](https://github.com/Ankur377823/rideops-escalation-check)** · **[Live app](https://rideops-escalation-check.vercel.app)**

**Problem.** In a case study of 1,444 support tickets, 486 went to engineering and 57% of those came back without a fix.

**Approach.** A short check runs before an agent escalates. It shows similar past tickets, lists known issues, and writes a handoff note that states what is missing.

- **Monitor** mode warns and logs gaps, while **Enforce** mode blocks incomplete escalations
- 34 tests, including one full end-to-end journey

</details>

<details>
<summary><b>Telco Churn Analysis: who leaves, and what to do</b></summary>

<img src="assets/tech/python.svg" height="22" alt="python"> <img src="assets/tech/pandas.svg" height="22" alt="pandas"> <img src="assets/tech/scikit-learn.svg" height="22" alt="scikit learn"> <img src="assets/tech/pytest.svg" height="22" alt="pytest">

**[Code](https://github.com/Ankur377823/Telco-churn-analysis)**

**Problem.** Find out why customers leave, and whether a discount would be worth its cost.

| Finding | |
|:--|--:|
| Monthly recurring revenue lost in the quarter | **30.5%** |
| Churn on month-to-month plans, compared with annual plans | **42.7%** vs 6.8% |
| Test AUC of the chosen model | **0.853** |

**Decision.** I compared 18 model setups and chose logistic regression, because it was almost as accurate as the best one and easier to explain. I also designed an A/B test for the discount, including its cost and sample size. The test has not been run.

</details>

<details>
<summary><b>More projects</b></summary>

| Project | What it does |
|:--|:--|
| [Botpress Scanner](https://github.com/Ankur377823/Botpress-Connector) ([live](https://botpress-connector-29gl.onrender.com/)) | Attacks live chatbots to find weak spots, with 26 tests |
| [MedRec](https://github.com/Ankur377823/medication-reconciliation-service) ([live](https://medication-reconciliation-service-1-y257.onrender.com/)) | Compares medicine lists from several clinics and tracks how each conflict was resolved |
| [NimbusDesk Q&A](https://github.com/Ankur377823/NimbusDesk-Documentation-Q-A) | Answers from company documents and flags when sources disagree |
| [Car Price API](https://github.com/Ankur377823/fastapi-Project) | Serves a price model with login, caching and monitoring |
| [Loan Default Risk](https://github.com/Ankur377823/Loan-Default-Risk-Prediction-API) | Predicts loan repayment and explains why |
| [Machine Failure Prediction](https://github.com/Ankur377823/machine-failure-prediction) | Predicts the type of failure from sensor readings |

</details>

## Tech stack

<picture><source media="(max-width: 600px)" srcset="assets/stack-phone.webp"><img src="assets/stack.webp" width="100%" alt="Languages: Python, Go, C++, TypeScript, SQL. Backend: FastAPI, PostgreSQL, MongoDB, Redis, gRPC, OAuth. AI: PyTorch, LLM guardrails, AI agents, RAG, YOLO. Frontend: React, Next.js, Tailwind CSS. Shipping: Docker, Azure, GitHub Actions, Prometheus, Grafana."></picture>

## Daily progress

<picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Ankur377823/Ankur377823/progress/progress-phone.svg"><img src="https://raw.githubusercontent.com/Ankur377823/Ankur377823/progress/progress.svg" width="100%" alt="My GitHub contributions per week over the last six months"></picture>

<a href="https://github.com/Ankur377823"><img src="https://raw.githubusercontent.com/Ankur377823/Ankur377823/progress/year.svg" width="408" alt="My GitHub totals for the last 12 months"></a>
<a href="https://github.com/Ankur377823?tab=repositories"><img src="https://raw.githubusercontent.com/Ankur377823/Ankur377823/progress/languages.svg" width="408" alt="Top languages in my public repositories"></a>

<sub>Drawn from public GitHub data by [a script in this repository](scripts/progress.py), updated every day.</sub>

## Education and awards

- **Education:** B.Tech, NIT Calicut, 2023 to 2027, CGPA 8.24
- **Awards:** Flipkart GRiD 8.0 national semifinalist, and 2nd nationally at Yuva Manthan 2024
- **Leadership:** Head of the Expo Committee at Tathva, NIT Calicut's tech fest
- **Community:** AI/ML team member, Google Developer Student Club, 2024 to 2026

<div align="center">

**Hiring, or building something in AI security? Let's talk.**

<a href="mailto:ankurrajput7050@gmail.com"><img src="assets/btn-email-me.webp" height="44" alt="Email me"></a>
<a href="https://www.linkedin.com/in/ankur-singh0112/"><img src="assets/btn-linkedin.webp" height="44" alt="LinkedIn"></a>

</div>
