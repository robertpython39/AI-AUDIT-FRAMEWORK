# AI Audit Lab Roadmap

## Project Status

Current Version: MVP 0.1

Objective:
Build a local-first AI auditing framework capable of testing, monitoring and evaluating LLMs, RAG applications and AI agents.

---

# Phase 0 - Foundation ✅

## Completed

### Development Environment

- [x] Git
- [x] Python
- [x] PyCharm Professional
- [x] Virtual Environment (venv)

### Infrastructure

- [x] Docker Desktop
- [x] PostgreSQL
- [x] DBeaver

### AI Runtime

- [x] Ollama
- [x] Qwen 3.5 9B local model
- [x] GPU acceleration

### Core Integration

- [x] Python → Ollama
- [x] Python → PostgreSQL
- [x] Prompt execution
- [x] Audit run persistence

---

# Phase 1 - Core Audit Engine

Status: In Progress

## Goals

Create a reusable audit execution framework.

### Tasks

- [x] Database connection layer
- [x] Model configuration
- [x] Audit run storage
- [ ] Environment configuration (.env)
- [ ] Logging
- [ ] Error handling
- [ ] Configuration validation

### Deliverables

- Audit Service
- Database Service
- Configuration Service

---

# Phase 2 - Dataset Management

Status: Planned

## Goals

Create reusable prompt datasets.

### Tasks

- [ ] Banking dataset
- [ ] Customer Support dataset
- [ ] Insurance dataset
- [ ] E-commerce dataset

### Features

- CSV import
- CSV export
- Dataset versioning
- Dataset metadata

### Deliverables

datasets/
├── banking/
├── support/
├── insurance/
└── ecommerce/

---

# Phase 3 - Evaluation Engine

Status: Planned

## Goals

Automatically evaluate AI responses.

### Technologies

- DeepEval
- Custom evaluators

### Metrics

- Correctness
- Relevancy
- Faithfulness
- Hallucination Detection
- Consistency

### Tasks

- [ ] DeepEval installation
- [ ] Evaluation service
- [ ] Score storage
- [ ] Pass / Fail logic

---

# Phase 4 - AI Observability

Status: Planned

## Goals

Track prompts, responses and model behaviour.

### Technologies

- Langfuse

### Tasks

- [ ] Langfuse deployment
- [ ] Tracing
- [ ] Prompt tracking
- [ ] Cost tracking
- [ ] Latency tracking

---

# Phase 5 - Reporting Engine

Status: Planned

## Goals

Generate business-friendly reports.

### Outputs

- HTML reports
- PDF reports
- CSV exports

### Metrics

- Success Rate
- Failure Rate
- Average Response Time
- Hallucination Index
- Model Comparison

---

# Phase 6 - Multi-Model Benchmarking

Status: Planned

## Models

- Qwen
- Llama
- Phi
- OpenAI
- Anthropic

### Tasks

- [ ] Model comparison framework
- [ ] Benchmark datasets
- [ ] Quality scoring
- [ ] Performance scoring

---

# Phase 7 - RAG Testing

Status: Planned

## Goals

Audit Retrieval-Augmented Generation systems.

### Metrics

- Retrieval Accuracy
- Context Relevance
- Context Recall
- Faithfulness

### Technologies

- RAGAS

---

# Phase 8 - Dashboard

Status: Planned

## Goals

Visualize audit results.

### Features

- Audit Runs
- Evaluation Results
- Historical Trends
- Model Comparison
- Dataset Management

---

# Phase 9 - Client Management

Status: Planned

## Goals

Support multiple customers.

### Features

- Client Profiles
- Project Separation
- Dataset Isolation
- Audit History

---

# Phase 10 - SaaS MVP

Status: Future

## Goals

Convert AI Audit Lab into a SaaS platform.

### Core Features

- User Authentication
- Multi-Tenant Architecture
- Billing
- Subscription Plans
- Team Management

### Target Users

- AI Startups
- SaaS Companies
- Enterprise AI Teams

---

# Technical Debt Backlog

### Architecture

- [ ] Repository Pattern
- [ ] Service Layer Refactoring
- [ ] Unit Tests
- [ ] Integration Tests

### Security

- [ ] Secrets Management
- [ ] Environment Separation
- [ ] Database Backups

### DevOps

- [ ] CI/CD Pipeline
- [ ] Docker Compose Standardization
- [ ] Deployment Automation

---

# Success Milestones

## Milestone 1 ✅

Local AI execution

## Milestone 2 ✅

Database persistence

## Milestone 3

Automated evaluation

## Milestone 4

Observability

## Milestone 5

Reporting

## Milestone 6

First external client

## Milestone 7

First recurring revenue

## Milestone 8

SaaS MVP launch