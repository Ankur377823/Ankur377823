<picture><source media="(max-width: 600px)" srcset="assets/banner-phone.svg"><img src="assets/banner.svg" width="100%" alt="Ankur Kumar Singh. I build AI systems, and the guardrails that keep them safe."></picture>

I'm a final-year B.Tech student at NIT Calicut who builds backends and AI products, then keeps them running. **Open to backend and applied AI roles from 2027.**

<a href="https://portfolio-puce-nine-11.vercel.app/"><img src="assets/btn-portfolio.svg" height="36" alt="Portfolio"></a>
<a href="https://portfolio-puce-nine-11.vercel.app/assets/resume.pdf"><img src="assets/btn-resume.svg" height="36" alt="Resume"></a>
<a href="https://www.linkedin.com/in/ankur-singh0112/"><img src="assets/btn-linkedin.svg" height="36" alt="LinkedIn"></a>
<a href="https://leetcode.com/u/Ankur_rajput123/"><img src="assets/btn-leetcode.svg" height="36" alt="LeetCode"></a>
<a href="https://www.kaggle.com/ankur2006"><img src="assets/btn-kaggle.svg" height="36" alt="Kaggle"></a>
<a href="mailto:ankurrajput7050@gmail.com"><img src="assets/btn-email.svg" height="36" alt="Email"></a>

## In production

<a href="https://20-219-138-38.sslip.io"><picture><source media="(max-width: 600px)" srcset="assets/job-bot-phone.svg"><img src="assets/job-bot.svg" width="100%" alt="Job Bot. Finds jobs, fills in the forms and emails recruiters. 20 live users, 1,000+ applications, 600+ recruiter emails. A FastAPI server decides every step. Open the live app."></picture></a>

### Incident log

Real failures from running Job Bot, and what I changed.

<details open>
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

## On the job

**Software Engineering Intern at Wingback**, an AI security platform, June to November 2026.

- Built the Databricks Unity Gateway integration end to end, so Databricks can allow or block LLM traffic
- Added 5 LLM providers to the AI gateway, including DeepSeek, Kimi and xAI Grok
- Extended policy enforcement to 6 AI coding agents, including Copilot, Cursor and Codex
- Shipped a 9-part pipeline that tracks which skills AI agents load, from sensor to UI
- Built the endpoint agent's end-to-end test suite, with CI

## On GitHub

Click a card to see the code.

<a href="https://github.com/Ankur377823/Smart-Road-Audit"><img src="assets/smartroad.svg" width="418" alt="SmartRoad Audit. Finds and grades potholes from a phone camera. Server memory cut from 500 MB to 90 MB."></a>
<a href="https://github.com/Ankur377823/ControlPlane-AI"><img src="assets/controlplane.svg" width="418" alt="ControlPlane AI. Checks what AI agents do before they do it. 163 tests."></a>
<a href="https://github.com/Ankur377823/hybrid-rag-search"><img src="assets/rag.svg" width="418" alt="Hybrid RAG Search. Answers from your documents, with proof. 71 tests, 83 percent coverage."></a>
<a href="https://github.com/Ankur377823/Botpress-Connector"><img src="assets/botpress.svg" width="418" alt="Botpress Red-Team Scanner. Attacks live chatbots to find weak spots."></a>
<a href="https://github.com/Ankur377823/it-ticket-assistant"><img src="assets/tickets.svg" width="418" alt="IT Ticket Assistant. Suggests fixes only when past tickets prove it. A team project for the HCLTech hackathon."></a>
<a href="https://github.com/Ankur377823/Telco-churn-analysis"><img src="assets/churn.svg" width="418" alt="Telco Churn Analysis. 30.5 percent of revenue lost to churn. 18 models compared, test AUC 0.853."></a>

**Try them live:** [SmartRoad Audit](https://smart-road-audit-1.onrender.com/) · [ControlPlane AI](https://controlplane-ai-utso.onrender.com/) · [Botpress Scanner](https://botpress-connector-29gl.onrender.com/)<br>
<sub>These run on a free tier, so the first visit can take up to a minute.</sub>

### Design notes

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

- [Medication Reconciliation](https://github.com/Ankur377823/medication-reconciliation-service): merges a patient's medicine lists and flags conflicts
- [Car Price API](https://github.com/Ankur377823/fastapi-Project): a model served with login, caching and monitoring
- [Loan Default Risk](https://github.com/Ankur377823/Loan-Default-Risk-Prediction-API): predicts repayment and explains why
- [Escalation Check](https://github.com/Ankur377823/rideops-escalation-check): helps support agents avoid needless escalations ([live](https://rideops-escalation-check.vercel.app))
- [NimbusDesk Q&A](https://github.com/Ankur377823/NimbusDesk-Documentation-Q-A): company document answers that flag when sources disagree
- [Insurance Premium Prediction](https://github.com/Ankur377823/Insurance-premium-prediction): predicts a premium category from personal details
- [Machine Failure Prediction](https://github.com/Ankur377823/machine-failure-prediction): predicts the type of failure from sensor readings

</details>

## Toolbox

<picture><source media="(max-width: 600px)" srcset="assets/stack-phone.svg"><img src="assets/stack.svg" width="100%" alt="Languages: Python, Go, SQL, C++. Backend: FastAPI, gRPC, OAuth, PostgreSQL, Redis. AI: LLM guardrails, RAG, AI agents, PyTorch, YOLO. Shipping: Docker, Azure, CI, Prometheus, Grafana."></picture>

## Beyond the code

- **Education:** B.Tech, NIT Calicut, 2023 to 2027, CGPA 8.24
- **Awards:** Flipkart GRiD 8.0 national semifinalist, and 2nd place nationally at the Yuva Manthan hackathon (2024)
- **Leadership:** Head of the Expo Committee at Tathva, NIT Calicut's tech fest, bringing startups to campus
- **Community:** AI/ML team member at Google Developer Student Club, 2024 to 2026
- **Problem solving:** 800+ LeetCode problems, global rank under 60,000

**Hiring, or building something in AI security?** [Email me](mailto:ankurrajput7050@gmail.com) or find me on [LinkedIn](https://www.linkedin.com/in/ankur-singh0112/).
