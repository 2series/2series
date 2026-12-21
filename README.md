<p align="center">
  <a href="https://rihadvariawa.carrd.co/" target="_blank" rel="noreferrer">
    <img src="./assets/neofetch.svg" alt="Rihad Variawa" />
  </a>
</p>

<p align="center">
  <a href="https://cal.com/rihad-variawa" target="_blank"><img src="https://img.shields.io/badge/Schedule_a_Call-cal.com-0B1320?style=for-the-badge&logo=googlecalendar&logoColor=5EEAD4&labelColor=17253B" alt="Schedule a Call"/></a>
  <a href="https://rihadvariawa.carrd.co/" target="_blank"><img src="https://img.shields.io/badge/Portfolio-carrd.co-0B1320?style=for-the-badge&logo=About.me&logoColor=E0B56C&labelColor=17253B" alt="Portfolio"/></a>
  <a href="https://www.linkedin.com/in/rihadvariawa/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-Connect-0B1320?style=for-the-badge&logo=linkedin&logoColor=38BDF8&labelColor=17253B" alt="LinkedIn"/></a>
  <a href="https://medium.com/@rihadvariawa" target="_blank"><img src="https://img.shields.io/badge/Writing-Medium-0B1320?style=for-the-badge&logo=medium&logoColor=EFE9DE&labelColor=17253B" alt="Medium"/></a>
  <a href="mailto:rihadv021@gmail.com"><img src="https://img.shields.io/badge/Email-rihadv021%40gmail.com-0B1320?style=for-the-badge&logo=gmail&logoColor=E07A5F&labelColor=17253B" alt="Email"/></a>
</p>

**TL;DR:** Twelve years across prop trading desks, Tier-1 banking, and FinTech taught me one rule: **complexity is easy—boring reliability under load is hard.** I build high-throughput `Python / FastAPI` backends, event-driven streaming (`Kafka / AWS Kinesis`), and deterministic `LangGraph / MCP` agent runtimes that stay under **15ms p99** at **2 TB/hr**. Based in South Africa (`UTC+2`), working remote across **UK / EU / US EST**.

---

### How I Build (Non-Negotiables)

- **No silent tool failures in AI.** Every `LangGraph` step and **MCP** tool call runs behind strict `Pydantic` I/O contracts and state checkpoints, if a model drifts, the runtime catches it before production sees it.
- **Backpressure beats heroics.** Decouple burst ingestion (`Kafka / Kinesis`) from stateful writes (`TimescaleDB / Redis`), enforce idempotency keys at the boundary, and build DLQ replay before you need it at 3 AM.
- **Zero-trust & observable from commit one.** Secrets inject at runtime (`Vault`), schema drift blocks CI (`Great Expectations`), and every span carries `OpenTelemetry` latency + token telemetry.

---

### Production Blueprint

```mermaid
flowchart LR
    A["Ingestion & Streams<br/>(Kafka · AWS Kinesis · 2 TB/hr)"] --> B["Async API Gateway<br/>(FastAPI · HTTP 202 · sub-5ms)"]
    B --> C["State & Idempotency<br/>(Redis Broker · DynamoDB)"]
    B --> D["Agentic Execution<br/>(LangGraph · MCP · Pydantic)"]
    D --> E["Hybrid Data Layer<br/>(pgvector · TimescaleDB)"]
    B --> F["Telemetry & Release Gates<br/>(OpenTelemetry · Datadog · Vault)"]
    D --> F
    E --> F
```

---

### What I'm Building Now

- **Enterprise Agentic Runtimes & MCP Servers** *(Applied Systems Lab)* — Multi-step enterprise workflows with deterministic schema validation, hybrid retrieval (`pgvector` + `Pinecone`), and token telemetry cutting inference compute overhead by **28%**.
- [**async-ml-inference-redis-engine**](https://github.com/2series/async-ml-inference-redis-engine) — Non-blocking ML inference gateway returning `HTTP 202` UUID task tokens in **sub-5ms**, backed by a `Redis` TTL result broker (`ex=600`).
- [**enterprise-mlops-devsecops-pipeline**](https://github.com/2series/enterprise-mlops-devsecops-pipeline) — 3-stage blocking release gate with runtime `HashiCorp Vault (KV v2)` secret injection, `Great Expectations` PR validation, and `MLflow` + `PostgreSQL` + `SeaweedFS (S3)` model promotion.

### Before That

- **Tier-1 Banking Infrastructure** *(Systemiclogic, 2021–2022)* — Inherited deadlock-prone `PostgreSQL` monoliths; led a zero-downtime migration to partitioned `TimescaleDB` hypertables (**3x** query throughput across **1B+ rows**) and cut MTTR by **55%** with circuit breakers and DLQ replay workers.
- **FinTech Event Routing at Scale** *(Malastare / Sino HK, 2015–2021)* — Replaced brittle synchronous pipelines with `AWS Kinesis` + `Redis` buffering (**2,000+ RPS**, zero message loss), enforced strict `DynamoDB` idempotency, and built async double-entry ledger reconciliation cutting settlement windows by **60%**.
- **Low-Latency Quantitative Systems** *(APAC Prop Desks, Shanghai & Seoul, 2010–2015)* — Engineered algorithmic pricing engines in `Python` handling **$50M+ daily quoting volume**, tuning Linux kernel sockets (`TCP_NODELAY`, `epoll`) for **sub-5ms** execution and **99.99%** feed uptime.

---

### Core Stack

`Python 3.11+` · `FastAPI` · `AsyncIO` · `TypeScript` · `LangGraph` · `MCP` · `Pydantic` · `Apache Kafka` · `AWS Kinesis` · `PostgreSQL` · `TimescaleDB` · `pgvector` · `Redis` · `AWS` · `Kubernetes (EKS/AKS)` · `Docker` · `Terraform` · `OpenTelemetry` · `Datadog` · `HashiCorp Vault`
