<h1 align="center">Hi, I'm Ashhad 👋</h1>

<p align="center">
Final-year CS student at FAST NUCES, Karachi. I build backend services and ML systems,<br>
and I benchmark them before I trust them.
</p>

<p align="center">
  <a href="https://linkedin.com/in/AshhadHassan"><img src="https://img.shields.io/badge/LinkedIn-AshhadHassan-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:AshhadHasan123@gmail.com"><img src="https://img.shields.io/badge/Email-AshhadHasan123%40gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white" alt="Email"></a>
  <img src="https://img.shields.io/badge/Open%20to-full%20stack%20%C2%B7%20backend%20%C2%B7%20.NET%20%C2%B7%20ML%20%C2%B7%20QA-2ea44f?style=flat-square" alt="Open to roles">
</p>

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,ts,cs,dotnet,fastapi,react,nextjs,postgres,redis,rabbitmq,docker,kubernetes,githubactions,pytorch,sklearn&perline=15" alt="Python, TypeScript, C#, .NET, FastAPI, React, Next.js, PostgreSQL, Redis, RabbitMQ, Docker, Kubernetes, GitHub Actions, PyTorch, scikit-learn">
</p>

## What I've built

<table>
<tr>
<td width="50%" valign="top">

### [Nokri](https://github.com/Ashhadhassan/Nokri)
Upload a resume, get the jobs you fit and the skills to learn next. Three ranking engines, a React app with a job explorer and a "what if I learn X?" simulator, 170+ tests in CI.

`FastAPI` `LightGBM` `FAISS` `React` `Docker`

</td>
<td width="50%" valign="top">

### [Pantry-Solver](https://github.com/Ashhadhassan/Pantry-Solver)
Tell it what's in your kitchen and it ranks 227,482 recipes by how little you'd need to buy, with an itemised receipt for every score. Team project; I built the data pipeline and index.

`Python` `pandas` `FastAPI` `React`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [MarketHub](https://github.com/Ashhadhassan/MarketHUb)
Multi-vendor shop split into six .NET 8 services. Checkout is a saga over RabbitMQ that releases stock when payment fails, and the tests prove it.

`.NET 8` `MassTransit` `RabbitMQ` `SQL Server` `YARP`

</td>
<td width="50%" valign="top">

### [Z-Shield AI](https://github.com/Ashhadhassan/Hackathon-Procom-26)
Built at PROCOM '26 for JS Bank's AI in Banking challenge: flags odd transactions with Isolation Forest and catches phishing text with an LLM, falling back to rules when it's offline.

`FastAPI` `scikit-learn` `Llama 3` `React`

</td>
</tr>
</table>

## A result I like

On Nokri I trained a LightGBM learning-to-rank model and an embedding search, then scored everything on 222 human-labelled resumes. The plain TF-IDF baseline won, so TF-IDF is what ships.

| Engine | NDCG@5 | p95 latency |
|---|---|---|
| Random order (the floor) | 0.662 | |
| **TF-IDF** (shipped) | **0.721** | 4 ms |
| MiniLM + FAISS | 0.698 | 92 ms |
| LightGBM LambdaRank | 0.696 | 196 ms |

<sub>95% bootstrap confidence intervals and the full write-up are in the <a href="https://github.com/Ashhadhassan/Nokri">Nokri README</a>.</sub>

## Right now

- Final-year project: finding the root cause of microservice failures when distributed traces go missing (Kubernetes, 10 services, injected faults).
- Also on here: [DocMind](https://github.com/Ashhadhassan/DocMind), a multi-tenant document search API on pgvector, and a [pushdown automaton visualiser](https://github.com/Ashhadhassan/University-Projects) from my Theory of Automata course.
