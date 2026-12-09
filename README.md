# Syed Ashhad Hassan

Computer Science student at FAST National University, Pakistan. I build backend services and applied ML systems, mostly in Python, TypeScript and C#, and I like measuring whether a system actually works before calling it done.

## Featured projects

**[Nokri](https://github.com/Ashhadhassan/Nokri)**: resume-to-job matcher. A FastAPI backend with three ranking engines (TF-IDF, MiniLM embeddings with FAISS, and a LightGBM LambdaRank re-ranker with calibrated fit bands) and a React + TypeScript web app with a job explorer and skill-gap insights. Runs with Docker, nginx, Postgres and Redis; CI runs Playwright end-to-end tests and Lighthouse. On 222 human-labelled test queries, the default engine reaches NDCG@5 0.721 against 0.662 for random ordering (95% bootstrap CIs in the repo).

**[MarketHub](https://github.com/Ashhadhassan/MarketHUb)**: multi-vendor e-commerce platform built as .NET 8 microservices with a React frontend. Database per service, a MassTransit saga over RabbitMQ for the order flow with stock release when payment fails, CQRS with MediatR, a YARP gateway and OpenTelemetry tracing.

**[DocMind](https://github.com/Ashhadhassan/DocMind)**: multi-tenant document retrieval API on FastAPI and PostgreSQL with pgvector: API-key tenants, per-tenant rate limiting, background ingestion and cited extractive answers.

## Stack

- **Languages:** Python, TypeScript, JavaScript, C#, C++, C, SQL
- **Backend:** FastAPI, ASP.NET Core, Express, PostgreSQL, Redis, RabbitMQ
- **ML and search:** scikit-learn, LightGBM, sentence-transformers, FAISS, pgvector
- **Frontend:** React, Next.js, Tailwind CSS
- **Tooling:** Docker, nginx, GitHub Actions, Playwright
