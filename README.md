<p align="center">
  <a href="https://rihadvariawa.carrd.co/" target="_blank" rel="noreferrer">
    <img src="./assets/neofetch.svg" alt="Rihad Variawa" />
  </a>
</p>

<p align="center">
  <a href="https://cal.com/rihad-variawa" target="_blank"><img src="https://img.shields.io/badge/Book_a_Call-cal.com-0B1320?style=for-the-badge&logo=googlecalendar&logoColor=5EEAD4&labelColor=17253B" alt="Schedule a Call"/></a>
  <a href="https://rihadvariawa.carrd.co/" target="_blank"><img src="https://img.shields.io/badge/Portfolio-carrd.co-0B1320?style=for-the-badge&logo=About.me&logoColor=E0B56C&labelColor=17253B" alt="Portfolio"/></a>
  <a href="https://www.linkedin.com/in/rihadvariawa/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-Connect-0B1320?style=for-the-badge&logo=linkedin&logoColor=38BDF8&labelColor=17253B" alt="LinkedIn"/></a>
  <a href="https://medium.com/@rihadvariawa" target="_blank"><img src="https://img.shields.io/badge/Writing-Medium-0B1320?style=for-the-badge&logo=medium&logoColor=EFE9DE&labelColor=17253B" alt="Medium"/></a>
  <a href="mailto:rihadv021@gmail.com"><img src="https://img.shields.io/badge/Email-rihadv021%40gmail.com-0B1320?style=for-the-badge&logo=gmail&logoColor=E07A5F&labelColor=17253B" alt="Email"/></a>
</p>

**TL;DR:** Principal Software Engineer with **12+ years** building systems that don't drop packets, deadlock under load, or hallucinate in production. I build high-throughput `Python / FastAPI` backends, event-driven streaming (`Kafka / AWS Kinesis`), and deterministic `LangGraph / MCP` agent runtimes. Based in South Africa (`UTC+2`), working remote across **UK / EU / US EST**.

---

### What I'm building now

- **Production Agentic Runtimes & MCP Servers** *(Applied Systems Lab)* — Orchestrating multi-step enterprise agents with `LangGraph`, custom **Model Context Protocol (MCP)** tool servers, and strict `Pydantic` I/O contracts so tool calls never silently fail. Hybrid retrieval (`pgvector` + `Pinecone`) + token telemetry cut inference compute overhead by **28%**, with end-to-end tracing in `OpenTelemetry` & `Datadog`.
- [**async-ml-inference-redis-engine**](https://github.com/2series/async-ml-inference-redis-engine) — Non-blocking ML inference gateway using `HTTP 202 Accepted` UUID task tokenization and a `Redis` TTL result broker (`ex=600`) to keep API response times **< 5ms** under burst load.
- [**enterprise-mlops-devsecops-pipeline**](https://github.com/2series/enterprise-mlops-devsecops-pipeline) — 3-stage blocking release pipeline with runtime `HashiCorp Vault (KV v2)` secret injection, `Great Expectations` PR schema-drift gates, and `MLflow` + `PostgreSQL` + `SeaweedFS (S3)` model promotion.

### Before that

- **Tier-1 Banking Infrastructure** *(Systemiclogic, 2021–2022)* — Inherited deadlock-prone monolithic `PostgreSQL` databases; led a zero-downtime migration to partitioned `TimescaleDB` hypertables (**3x** query throughput across **1B+ rows**) and cut Mean Time to Recovery by **55%** with circuit breakers and DLQ replay workers.
- **FinTech Event Routing at Scale** *(Malastare / Sino HK, 2015–2021)* — Replaced brittle synchronous pipelines with `AWS Kinesis` + `Redis` buffering (**2,000+ RPS**, zero message loss), enforced strict `DynamoDB` idempotency, and built async double-entry ledger reconciliation cutting settlement windows by **60%**.
- **Sub-5ms Trading Systems** *(APAC Prop Desks, Shanghai & Seoul, 2010–2015)* — Engineered algorithmic pricing engines in `Python` handling **$50M+ daily quoting volume**, tuning Linux sockets (`TCP_NODELAY`, `epoll`) for **99.99%** feed availability.

---

### Core Stack

<p align="center">
  <img src="https://img.shields.io/badge/Python_3.11+-0B1320?style=for-the-badge&logo=python&logoColor=E0B56C" alt="Python"/>
  <img src="https://img.shields.io/badge/FastAPI-0B1320?style=for-the-badge&logo=fastapi&logoColor=5EEAD4" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/TypeScript-0B1320?style=for-the-badge&logo=typescript&logoColor=38BDF8" alt="TypeScript"/>
  <img src="https://img.shields.io/badge/LangGraph-0B1320?style=for-the-badge&logo=langchain&logoColor=5EEAD4" alt="LangGraph"/>
  <img src="https://img.shields.io/badge/Apache_Kafka-0B1320?style=for-the-badge&logo=apachekafka&logoColor=EFE9DE" alt="Kafka"/>
  <img src="https://img.shields.io/badge/PostgreSQL-0B1320?style=for-the-badge&logo=postgresql&logoColor=38BDF8" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/Redis-0B1320?style=for-the-badge&logo=redis&logoColor=E07A5F" alt="Redis"/>
  <img src="https://img.shields.io/badge/AWS-0B1320?style=for-the-badge&logo=amazonaws&logoColor=E0B56C" alt="AWS"/>
  <img src="https://img.shields.io/badge/Kubernetes-0B1320?style=for-the-badge&logo=kubernetes&logoColor=38BDF8" alt="Kubernetes"/>
  <img src="https://img.shields.io/badge/Docker-0B1320?style=for-the-badge&logo=docker&logoColor=5EEAD4" alt="Docker"/>
  <img src="https://img.shields.io/badge/Terraform-0B1320?style=for-the-badge&logo=terraform&logoColor=E0B56C" alt="Terraform"/>
  <img src="https://img.shields.io/badge/OpenTelemetry-0B1320?style=for-the-badge&logo=opentelemetry&logoColor=5EEAD4" alt="OpenTelemetry"/>
  <img src="https://img.shields.io/badge/Datadog-0B1320?style=for-the-badge&logo=datadog&logoColor=E07A5F" alt="Datadog"/>
</p>

---

### GitHub Activity

<p align="center">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=2series&background=0B1320&border=E0B56C&stroke=1E293B&ring=5EEAD4&fire=E07A5F&currStreakNum=EFE9DE&sideNums=EFE9DE&currStreakLabel=E0B56C&sideLabels=E0B56C&dates=94A3B8" alt="Rihad's GitHub Streak" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=2series&layout=compact&bg_color=0B1320&border_color=E0B56C&title_color=E0B56C&text_color=EFE9DE&hide=jupyter%20notebook,html,matlab" alt="Top Languages" />
</p>
