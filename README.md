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

## By the numbers

On Nokri I trained a LightGBM learning-to-rank model and an embedding search, then scored everything on 222 human-labelled resumes. The plain TF-IDF baseline won, and it's 20 to 50 times faster, so TF-IDF is what ships.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ashhadhassan/Ashhadhassan/main/assets/nokri-quality-dark.svg">
  <img src="https://raw.githubusercontent.com/Ashhadhassan/Ashhadhassan/main/assets/nokri-quality-light.svg" alt="Nokri NDCG@5 with 95% confidence intervals: TF-IDF 0.721, MiniLM + FAISS 0.698, LightGBM 0.696, random order 0.662" width="75%">
</picture>
<br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ashhadhassan/Ashhadhassan/main/assets/nokri-latency-dark.svg">
  <img src="https://raw.githubusercontent.com/Ashhadhassan/Ashhadhassan/main/assets/nokri-latency-light.svg" alt="Nokri p95 latency: TF-IDF 4 ms, MiniLM + FAISS 92 ms, LightGBM 196 ms" width="75%">
</picture>
</p>

Pantry-Solver gives up some recall for recipes you can actually cook: its picks need under one missing ingredient on average, less than half of what TF-IDF suggests.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ashhadhassan/Ashhadhassan/main/assets/pantry-eval-dark.svg">
  <img src="https://raw.githubusercontent.com/Ashhadhassan/Ashhadhassan/main/assets/pantry-eval-light.svg" alt="Pantry-Solver on 992 sessions: missing items in top 5 (IDF solver 0.89, TF-IDF 1.93, Jaccard 2.96, popularity 7.08) and Hit@10 (70.6%, 84.3%, 62.6%, 0.9%)" width="80%">
</picture>
</p>

<details>
<summary>Same numbers as a table</summary>

| Nokri engine | NDCG@5 [95% CI] | p95 latency |
|---|---|---|
| TF-IDF (shipped) | 0.721 [0.693 to 0.750] | 4 ms |
| MiniLM + FAISS | 0.698 [0.666 to 0.728] | 92 ms |
| LightGBM LambdaRank | 0.696 [0.663 to 0.729] | 196 ms |
| Random order | 0.662 [0.630 to 0.692] | |

| Pantry-Solver algorithm | Missing items in top 5 | Hit@10 |
|---|---|---|
| IDF solver (ours) | 0.89 | 70.6% |
| TF-IDF cosine | 1.93 | 84.3% |
| Unweighted Jaccard | 2.96 | 62.6% |
| Popularity | 7.08 | 0.9% |

Charts are drawn by [`assets/make_charts.py`](assets/make_charts.py) from the numbers in each project's README.
</details>

## GitHub activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.shion.dev/api?username=Ashhadhassan&show_icons=true&theme=github_dark&hide_border=true&bg_color=00000000">
    <img src="https://github-readme-stats.shion.dev/api?username=Ashhadhassan&show_icons=true&hide_border=true&bg_color=00000000" alt="GitHub stats" height="165">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.shion.dev/api/top-langs/?username=Ashhadhassan&layout=compact&langs_count=6&theme=github_dark&hide_border=true&bg_color=00000000">
    <img src="https://github-readme-stats.shion.dev/api/top-langs/?username=Ashhadhassan&layout=compact&langs_count=6&hide_border=true&bg_color=00000000" alt="Top languages" height="165">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=Ashhadhassan&theme=github-dark-blue&hide_border=true&background=00000000">
    <img src="https://streak-stats.demolab.com/?user=Ashhadhassan&hide_border=true&background=00000000" alt="Contribution streak">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ashhadhassan/Ashhadhassan/output/github-snake-dark.svg">
    <img src="https://raw.githubusercontent.com/Ashhadhassan/Ashhadhassan/output/github-snake.svg" alt="Contribution graph being eaten by a snake">
  </picture>
</p>

## Right now

- Final-year project: finding the root cause of microservice failures when distributed traces go missing (Kubernetes, 10 services, injected faults).
- Also on here: [DocMind](https://github.com/Ashhadhassan/DocMind), a multi-tenant document search API on pgvector, and a [pushdown automaton visualiser](https://github.com/Ashhadhassan/University-Projects) from my Theory of Automata course.
