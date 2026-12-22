<p align="center">
  <a href="https://2series.github.io/" target="_blank" rel="noreferrer">
    <img src="./assets/neofetch.svg" alt="Rihad Variawa" />
  </a>
</p>

<p align="center">
  <a href="https://cal.com/rihad-variawa" target="_blank"><img src="https://img.shields.io/badge/Call-cal.com-0B1320?style=for-the-badge&logo=googlecalendar&logoColor=5EEAD4&labelColor=17253B" alt="Schedule a Call"/></a>
  <a href="https://2series.github.io/" target="_blank"><img href="https://img.shields.io/badge/Site-2series.github.io-0B1320?style=for-the-badge&logo=About.me&logoColor=E0B56C&labelColor=17253B" alt="Portfolio"/></a>
  <a href="https://www.linkedin.com/in/rihadvariawa/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-Connect-0B1320?style=for-the-badge&logo=linkedin&logoColor=38BDF8&labelColor=17253B" alt="LinkedIn"/></a>
  <a href="https://medium.com/@rihadvariawa" target="_blank"><img src="https://img.shields.io/badge/Blog-Medium-0B1320?style=for-the-badge&logo=medium&logoColor=EFE9DE&labelColor=17253B" alt="Medium"/></a>
  <a href="mailto:rihadv021@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-0B1320?style=for-the-badge&logo=gmail&logoColor=E07A5F&labelColor=17253B" alt="Email"/></a>
</p>

> **TL;DR:** Anyone can spin up 40 AI agents and pray. Getting them to stop hallucinating, stop torching your token bill, and survive real traffic? **That’s what I do.**
>
> I’m Rihad. 12 years building systems where a bug actually costs real money—$50M/day trading engines, Tier-1 bank databases drowning in deadlocks, FinTech event routers, and now production agent runtimes that obey their contracts. South Africa (`UTC+2`) · remote across **UK / EU / US EST**.

---

### Rules I Don't Bend

- **Kill runaway swarms before they kill your bill.** 23 agents chasing one bug isn’t velocity—it’s expensive chaos. Small orchestrators, hard spend caps, strict checkpoints, ruthless pruning.
- **Models don’t get the benefit of the doubt.** Every LangGraph node and MCP tool call sits behind strict Pydantic schemas. Garbage output gets rejected at the boundary before a user ever sees it.
- **If it wakes someone up at 3 AM, make it boring.** Decouple burst ingestion (Kafka / Kinesis) from stateful writes (TimescaleDB / Redis), put idempotency keys on everything, and trace every millisecond and token with OpenTelemetry.
- **Taste beats hype.** Read the diff, benchmark the p99, delete what feels bloated, ship what actually holds up.

---

### Production Blueprint

```mermaid
flowchart LR
    A["Ingestion<br/>Kafka · Kinesis · 2 TB/hr"] --> B["Async Gateway<br/>FastAPI · HTTP 202 · sub-5ms"]
    B --> C["State & Idempotency<br/>Redis · DynamoDB"]
    B --> D["Agentic Runtime<br/>LangGraph · MCP · Pydantic"]
    D --> E["Data & Vectors<br/>pgvector · TimescaleDB"]
    C --> F["Observability<br/>OTel · Datadog · Vault"]
    E --> F
```

---

### What I'm Building Right Now

- **Agentic runtimes that don’t go rogue** *(Applied Systems Lab)* — Multi-step LangGraph workflows and custom MCP servers that don’t silently choke on weird tool payloads. Wired up hybrid retrieval (pgvector + Pinecone) and live token telemetry—**cut compute burn by 28%**.
- [**async-ml-inference-redis-engine**](https://github.com/2series/async-ml-inference-redis-engine) — Blocking HTTP threads on ML inference kills APIs. So I stopped blocking: hand back an `HTTP 202` + UUID ticket in **under 5ms**, let the worker grind, serve the result out of Redis (`ex=600`).
- [**enterprise-mlops-devsecops-pipeline**](https://github.com/2series/enterprise-mlops-devsecops-pipeline) — Zero `.env` files floating around. Secrets inject live from HashiCorp Vault (KV v2), bad data gets blocked at the PR by Great Expectations, and approved models roll straight through MLflow + SeaweedFS (S3).

### Receipts (Before This)

- **Pulled a Tier-1 bank DB out of deadlock hell** *(Systemiclogic, 2021–2022)* — Inherited a monolithic Postgres setup constantly locking up. Moved **1B+ rows** onto partitioned TimescaleDB **with zero downtime** (**3x faster**), then slashed MTTR by **55%** with circuit breakers and DLQ replay.
- **Stopped a FinTech from dropping money** *(Malastare / Sino HK, 2015–2021)* — Ripped out fragile sync pipes for AWS Kinesis + Redis (**2,000+ RPS**, zero lost events), locked down DynamoDB idempotency, survived regional AWS outages at **99.95% uptime**, and shrunk nightly settlement by **60%**.
- **Built sub-5ms trading engines in Asia** *(Prop Desks, Shanghai & Seoul, 2010–2015)* — Tuned raw Linux sockets (`TCP_NODELAY`, `epoll`) so Python pricing engines could eat **$50M+ a day** at **99.99% feed uptime** when markets went sideways.

---

### Tools I Actually Trust

| Layer | Stack |
|---|---|
| **Code & APIs** | Python 3.11+ · FastAPI · AsyncIO · TypeScript · gRPC · Pydantic |
| **AI & Streams** | LangGraph · MCP · pgvector · Pinecone · Apache Kafka · AWS Kinesis |
| **State & Data** | PostgreSQL · TimescaleDB · Redis · DynamoDB · MongoDB |
| **Infra & Eyes** | AWS · Kubernetes (EKS/AKS) · Docker · Terraform · OpenTelemetry · Datadog · Vault |

---

Got a gnarly backend, an agent swarm lighting cash on fire, or a latency spike nobody wants to touch?
**[Grab 15 minutes on my calendar →](https://cal.com/rihad-variawa)** *(No slides. No fluff. Just talk shop.)*
