# Syed Ashhad Hassan

Computer Science student at FAST National University, Pakistan. I build backend services and applied ML systems, mostly in Python, TypeScript and C#, and I like measuring whether a system actually works before calling it done.

## Featured projects

**[Nokri](https://github.com/Ashhadhassan/Nokri)**: resume-to-job matcher. A FastAPI backend with three ranking engines (TF-IDF, MiniLM embeddings with FAISS, and a LightGBM LambdaRank re-ranker with calibrated fit bands) and a React + TypeScript web app with a job explorer and skill-gap insights. Runs with Docker, nginx, Postgres and Redis; CI runs Playwright end-to-end tests and Lighthouse. On 222 human-labelled test queries, the default engine reaches NDCG@5 0.721 against 0.662 for random ordering (95% bootstrap CIs in the repo).

**[Pantry-Solver](https://github.com/Ashhadhassan/Pantry-Solver)**: explainable pantry-to-recipe recommender over 227,482 Food.com recipes (team project; I built the data pipeline and inverted index). Every score comes with an itemized ledger of matched and missing ingredients. Evaluated on 992 real user sessions against TF-IDF, Jaccard and popularity baselines: it needs far fewer missing ingredients than any baseline, while TF-IDF still recovers the held-out recipe more often. FastAPI + React.

**[MarketHub](https://github.com/Ashhadhassan/MarketHUb)**: multi-vendor e-commerce platform built as .NET 8 microservices with a React frontend. Database per service, a MassTransit saga over RabbitMQ for the order flow with stock release when payment fails (covered by saga tests), CQRS with MediatR, a rate-limited YARP gateway and OpenTelemetry tracing.

**[Z-Shield AI](https://github.com/Ashhadhassan/Hackathon-Procom-26)**: fraud-monitoring console built for the PROCOM '26 JS Bank "AI in Banking" challenge. Isolation Forest scoring of transactions with per-transaction explanations, and phishing / prompt-injection text checks through an LLM with a rule-based fallback. FastAPI + React.

**Also:** [DocMind](https://github.com/Ashhadhassan/DocMind), a multi-tenant document retrieval API on FastAPI and pgvector, and a [pushdown automaton visualiser](https://github.com/Ashhadhassan/University-Projects) from my Theory of Automata course.

## Stack

- **Languages:** Python, TypeScript, JavaScript, C#, C++, C, SQL
- **Backend:** FastAPI, ASP.NET Core, Express, PostgreSQL, Redis, RabbitMQ
- **ML and search:** scikit-learn, LightGBM, sentence-transformers, FAISS, pgvector
- **Frontend:** React, Next.js, Tailwind CSS
- **Tooling:** Docker, nginx, GitHub Actions, Playwright
