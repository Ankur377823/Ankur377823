<picture><source media="(max-width: 600px)" srcset="assets/hero-phone.webp"><img src="assets/hero.webp" width="100%" alt="Ankur Kumar Singh. I build AI products people rely on. Backend and AI security engineer. NIT Calicut, class of 2027."></picture>

<a href="https://portfolio-puce-nine-11.vercel.app/"><img src="assets/btn-portfolio.webp" height="44" alt="Portfolio"></a>
<a href="https://portfolio-puce-nine-11.vercel.app/assets/resume.pdf"><img src="assets/btn-resume.webp" height="44" alt="Resume"></a>
<a href="https://www.linkedin.com/in/ankur-singh0112/"><img src="assets/btn-linkedin.webp" height="44" alt="LinkedIn"></a>
<a href="https://leetcode.com/u/Ankur_rajput123/"><img src="assets/btn-leetcode.webp" height="44" alt="LeetCode"></a>
<a href="https://www.kaggle.com/ankur2006"><img src="assets/btn-kaggle.webp" height="44" alt="Kaggle"></a>
<a href="mailto:ankurrajput7050@gmail.com"><img src="assets/btn-email.webp" height="44" alt="Email"></a>

**Open to backend and applied AI roles from 2027.**

## Products

<a href="https://20-219-138-38.sslip.io"><img src="assets/jobbot.webp" width="418" alt="Job Bot. Applies to jobs and emails recruiters every day. 20 live users, 1,000+ applications."></a>
<a href="https://github.com/Ankur377823/Smart-Road-Audit"><img src="assets/smartroad.webp" width="418" alt="SmartRoad Audit. Finds road risks and potholes from a phone. Server memory cut from 500 MB to 90 MB."></a>
<a href="https://github.com/Ankur377823/ControlPlane-AI"><img src="assets/controlplane.webp" width="418" alt="ControlPlane AI. Checks AI agent actions before they run. 163 automated tests."></a>
<a href="https://github.com/Ankur377823/medication-reconciliation-service"><img src="assets/medication.webp" width="418" alt="MedRec. Finds conflicts across patient medicine lists."></a>
<a href="https://github.com/Ankur377823/rideops-escalation-check"><img src="assets/escalation.webp" width="418" alt="Escalation Check. Stops support tickets engineering cannot fix. Built on 1,444 support tickets."></a>
<a href="https://github.com/Ankur377823/Telco-churn-analysis"><img src="assets/telco.webp" width="418" alt="Telco Churn Analysis. Finds which customers leave, and why. 18 models compared, test AUC 0.853."></a>

**Open the live apps:** [Job Bot](https://20-219-138-38.sslip.io) · [SmartRoad](https://smart-road-audit-1.onrender.com/) · [ControlPlane](https://controlplane-ai-utso.onrender.com/) · [MedRec](https://medication-reconciliation-service-1-y257.onrender.com/) · [Escalation Check](https://rideops-escalation-check.vercel.app) · [Botpress Scanner](https://botpress-connector-29gl.onrender.com/)<br>
<sub>Some run on a free tier, so the first visit can take up to a minute.</sub>

| Also built | What it does | Result |
|:--|:--|:--|
| [Hybrid RAG Search](https://github.com/Ankur377823/hybrid-rag-search) | Answers from documents and shows its sources | 71 tests, 83% coverage |
| [IT Ticket Assistant](https://github.com/Ankur377823/it-ticket-assistant) | Suggests fixes only when past tickets prove them | HCLTech AI Engineer Hackathon |
| [Botpress Scanner](https://github.com/Ankur377823/Botpress-Connector) | Attacks live chatbots to find weak spots | 26 tests, live demo |

## Experience

**Software Engineering Intern at Wingback**, an AI security platform, June to November 2026.

- Built the Databricks Unity Gateway integration end to end, so Databricks can allow or block LLM traffic
- Added 5 LLM providers to the AI gateway, including DeepSeek, Kimi and xAI Grok
- Extended policy enforcement to 6 AI coding agents, including Copilot, Cursor and Codex
- Shipped a 9-part pipeline that tracks which skills AI agents load, from sensor to UI
- Built the endpoint agent's end-to-end test suite, with CI

## Production incidents

Real failures from running Job Bot, and what I changed.

<details>
<summary><b>Every AI request failed after a routine rebuild</b></summary>

- **Cause:** a new Gemini SDK version used an API where my model names didn't exist. The extension mistook the error for a dropped connection and retried in a loop.
- **Fix:** pinned the version, added fallback between models, and made failures pause the job with a clear reason.

</details>

<details>
<summary><b>A network message overwrote a database file</b></summary>

- **Cause:** threads shared one Gmail connection and closed it twice. The second close hit a file number the database was using.
- **Fix:** one connection per thread, plus automatic repair and daily backups.

</details>

<details>
<summary><b>The AI kept typing "Negotiable" into a number field</b></summary>

- **Cause:** the model never saw the field's type or its error message, so it repeated the rejected answer.
- **Fix:** every form step now sends the type, the limits and the error.

</details>

## How they work

<details>
<summary><b>SmartRoad Audit:</b> why the AI runs on the phone, not the server</summary>

The first version ran the pothole model on the server, which was too heavy for a small machine. I moved it into the browser with ONNX Runtime Web.

| | Before | After |
|:--|:--|:--|
| Server memory | about 500 MB | **about 90 MB** |
| Where the model runs | server | **phone browser** |

Each pothole is then graded against Indian Roads Congress standards, so the output is a repair priority, not only a box on an image. Camera video never leaves the phone.

</details>

<details>
<summary><b>Hybrid RAG Search:</b> how it avoids confident wrong answers</summary>

1. Searches by meaning and by exact keywords, then merges both lists
2. Re-ranks 40 candidates and keeps the best 5
3. Writes an answer where every claim points to its source
4. Asks a second model whether each source really supports the claim
5. Says "I don't know" if confidence is too low

</details>

<details>
<summary><b>ControlPlane AI:</b> how an agent's action gets approved</summary>

1. Strips hidden characters and delimiter tricks from the text
2. Compares it with known attack patterns
3. Rates each tool call as low, medium, high or critical risk
4. Sends high-risk actions to a person for approval
5. Records every decision in a tamper-evident audit log

</details>

<details>
<summary><b>More repositories</b></summary>

- [Car Price API](https://github.com/Ankur377823/fastapi-Project): a model served with login, caching and monitoring
- [Loan Default Risk](https://github.com/Ankur377823/Loan-Default-Risk-Prediction-API): predicts repayment and explains why
- [NimbusDesk Q&A](https://github.com/Ankur377823/NimbusDesk-Documentation-Q-A): company document answers that flag when sources disagree
- [Insurance Premium Prediction](https://github.com/Ankur377823/Insurance-premium-prediction): predicts a premium category from personal details
- [Machine Failure Prediction](https://github.com/Ankur377823/machine-failure-prediction): predicts the type of failure from sensor readings

</details>

## Stack

<picture><source media="(max-width: 600px)" srcset="assets/stack-phone.webp"><img src="assets/stack.webp" width="100%" alt="Languages: Python, Go, C++, SQL. Backend: FastAPI, PostgreSQL, Redis, gRPC, OAuth. AI: PyTorch, LLM guardrails, AI agents, RAG, YOLO. Shipping: Docker, Azure, GitHub Actions, Prometheus, Grafana."></picture>

## Daily progress

<picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Ankur377823/Ankur377823/progress/progress-phone.svg"><img src="https://raw.githubusercontent.com/Ankur377823/Ankur377823/progress/progress.svg" width="100%" alt="My GitHub contributions per week over the last six months, with totals and top languages"></picture>

<sub>Drawn from public GitHub data by [a script in this repository](scripts/progress.py), updated every day.</sub>

## Education and awards

- **Education:** B.Tech, NIT Calicut, 2023 to 2027, CGPA 8.24
- **Awards:** Flipkart GRiD 8.0 national semifinalist, and 2nd place nationally at the Yuva Manthan hackathon (2024)
- **Leadership:** Head of the Expo Committee at Tathva, NIT Calicut's tech fest, bringing startups to campus
- **Community:** AI/ML team member at Google Developer Student Club, 2024 to 2026
- **Problem solving:** 800+ LeetCode problems, global rank under 60,000

**Hiring, or building something in AI security?** [Email me](mailto:ankurrajput7050@gmail.com) or find me on [LinkedIn](https://www.linkedin.com/in/ankur-singh0112/).
