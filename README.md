<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Ankur Kumar Singh. I build AI systems that run in production. 20 live users, 1,000+ applications sent, 5 LLM providers added, 800+ LeetCode problems solved.">
</picture>

Final-year B.Tech student at NIT Calicut. From June to November 2026 I was a software engineering intern at **Wingback**, an AI security platform, where I built a Databricks guardrail integration, added 5 LLM providers to the AI gateway and extended policy enforcement to 6 AI coding agents.

**[Portfolio](https://portfolio-puce-nine-11.vercel.app/)** · **[Resume](https://portfolio-puce-nine-11.vercel.app/assets/resume.pdf)** · **[LinkedIn](https://www.linkedin.com/in/ankur-singh0112/)** · **[Email](mailto:ankurrajput7050@gmail.com)**

## Job Bot: the one real people use

It finds matching jobs, fills in the applications and emails recruiters the right resume. The code is private, but **[the app is live](https://20-219-138-38.sslip.io)**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/job-bot-dark.svg">
  <img src="assets/job-bot-light.svg" width="100%" alt="Job Bot architecture: a Chrome extension fills forms, a FastAPI server decides each step, with PostgreSQL, Gemini and the Gmail API behind it.">
</picture>

## Bugs production taught me

<details open>
<summary><b>Every AI request failed after a routine rebuild</b></summary>

**Cause:** the rebuild pulled in a new major version of the Gemini SDK, which used an API version where my model names didn't exist. My server's 500 then looked like a dropped connection to the extension, so it retried in a loop.

**Fix:** pinned the SDK and API version, added fallback between models, and made failures pause the job with a clear reason.

</details>

<details>
<summary><b>A database file was overwritten by a network message</b></summary>

**Cause:** threads shared one Gmail connection and closed it twice. The second close hit a file number the database was already using.

**Fix:** one connection per thread, plus automatic database repair and daily backups.

</details>

<details>
<summary><b>The AI kept typing "Negotiable" into a number field</b></summary>

**Cause:** the model never saw the field's type or the error message, so it repeated the rejected answer until the bot gave up.

**Fix:** every form step now sends the field type, its limits and its error, so the model changes its answer.

</details>

## More things I've built

| | What makes it interesting | |
|:--|:--|:--|
| **SmartRoad Audit** | Finds and grades potholes in the browser. Moving the model off the server cut memory from 500 MB to 90 MB. | [Live](https://smart-road-audit-1.onrender.com/)&nbsp;·&nbsp;[Code](https://github.com/Ankur377823/Smart-Road-Audit) |
| **Hybrid RAG Search** | Answers from your documents, checks its own citations, and says "I don't know" when unsure. 71 tests. | [Code](https://github.com/Ankur377823/hybrid-rag-search) |
| **ControlPlane AI** | Checks prompts and AI agent actions against policy before they go through. | [Live](https://controlplane-ai-utso.onrender.com/)&nbsp;·&nbsp;[Code](https://github.com/Ankur377823/ControlPlane-AI) |
| **Botpress Red-Team Scanner** | Attacks live chatbots with injections and jailbreaks, then logs every result. | [Live](https://botpress-connector-29gl.onrender.com/)&nbsp;·&nbsp;[Code](https://github.com/Ankur377823/Botpress-Connector) |

<sub>Live demos run on a free tier, so the first visit can take up to a minute to wake up.</sub>

## Tools I reach for

**Languages** Python, Go, SQL, C++<br>
**Backend** FastAPI, gRPC, PostgreSQL, Redis, Docker, Azure<br>
**AI** LLM integrations, RAG, agents, guardrails, PyTorch, YOLO

Also: Flipkart GRiD 8.0 national semifinalist, and 2nd place at the Yuva Manthan hackathon.
