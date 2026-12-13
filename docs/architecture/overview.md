# AI Audit Lab Architecture Overview

## Purpose

AI Audit Lab is a local-first AI quality engineering platform designed to evaluate, audit and monitor AI systems.

The platform applies traditional software quality assurance principles to modern AI applications such as:

- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG) systems
- AI Agents
- Conversational AI platforms
- AI-powered SaaS products

---

# Current Architecture

The current architecture is intentionally simple and focused on building a reliable foundation.

```text
Python
    │
    ▼
Audit Service
    │
    ▼
Ollama
    │
    ▼
Qwen 3.5 9B
    │
    ▼
PostgreSQL
    │
    ▼
DBeaver
```

---

# Component Overview

## Python

Main application layer.

Responsibilities:

- Prompt execution
- Audit orchestration
- Database communication
- Integrations
- Reporting

Technology:

```text
Python 3.14
```

---

## Ollama

Local model runtime.

Responsibilities:

- Model hosting
- Model execution
- Local inference

Current model:

```text
Qwen3.5-9B-GGUF
```

Benefits:

- Local execution
- Zero cloud costs
- Data privacy
- Fast experimentation

---

## Large Language Model

Current model:

```text
Qwen 3.5 9B
```

Responsibilities:

- Generate responses
- Simulate customer AI systems
- Execute benchmark tasks

Future models:

- Llama
- Phi
- OpenAI GPT
- Anthropic Claude

---

## PostgreSQL

Primary persistence layer.

Responsibilities:

- Store audit runs
- Store prompts
- Store responses
- Store evaluation scores
- Store execution metrics

Current tables:

```text
audit_runs
```

Future tables:

```text
audit_evaluations
datasets
clients
reports
models
```

---

## DBeaver

Database administration and inspection tool.

Responsibilities:

- Query execution
- Data validation
- Database exploration
- Reporting support

---

# Current Audit Workflow

The current workflow is fully operational.

```text
Prompt
    ▼
Audit Service
    ▼
Ollama
    ▼
Qwen 3.5
    ▼
Response
    ▼
PostgreSQL
```

Example:

```text
"What is regression testing?"
```

↓

```text
Generated Answer
```

↓

```text
Stored in audit_runs table
```

---

# Current Folder Structure

```text
AI-AUDIT-LAB/

clients/
framework/
datasets/
reports/
experiments/
docs/
docker/
scripts/
```

---

# Framework Structure

```text
framework/

config/
utils/
runner/
repositories/
services/
integrations/
reporters/
evaluators/
```

---

## config

Application configuration.

Examples:

- Database configuration
- Model configuration

---

## utils

Reusable helper components.

Examples:

- Database utilities
- Common functions

---

## runner

Execution layer.

Responsibilities:

- Execute prompts
- Execute benchmark runs
- Execute audit workflows

---

## repositories

Database access layer.

Responsibilities:

- SQL execution
- Data persistence
- Data retrieval

Current repository:

```text
audit_runs_repository.py
```

---

## services

Business logic layer.

Responsibilities:

- Execute AI audits
- Coordinate repositories
- Coordinate model integrations

Current service:

```text
audit_service.py
```

---

# Design Principles

## Local First

Everything should run locally whenever possible.

Benefits:

- Reduced costs
- Better privacy
- Faster iteration

---

## Modular Design

Every component should be replaceable.

Examples:

```text
Qwen
↓
Can be replaced with
↓
Llama
```

```text
PostgreSQL
↓
Can be replaced with
↓
Managed PostgreSQL
```

---

## Database Driven

Audit results must be stored.

No audit should be lost after execution.

All executions should be traceable.

---

## Reproducibility

Every prompt execution must be reproducible.

Required information:

- Prompt
- Model
- Response
- Timestamp
- Execution duration

---

# Planned Architecture

Future architecture:

```text
Python
    │
    ▼
Audit Engine
    │
    ▼
Langfuse
    │
    ▼
DeepEval
    │
    ▼
Evaluation Engine
    │
    ▼
PostgreSQL
    │
    ▼
Reporting Engine
    │
    ▼
Dashboard
```

---

# Future Components

## Langfuse

AI observability platform.

Will provide:

- Tracing
- Prompt history
- Latency monitoring
- Cost tracking

---

## DeepEval

Evaluation framework.

Will provide:

- Correctness scoring
- Faithfulness scoring
- Hallucination detection
- Regression testing

---

## Reporting Engine

Generates:

- HTML reports
- PDF reports
- Audit summaries

---

## Dashboard

Visual presentation layer.

Future features:

- Audit history
- Evaluation metrics
- Benchmark results
- Client management

---

# Current Maturity Level

Current Version:

```text
MVP 0.1
```

Implemented:

✅ Local LLM execution

✅ Database persistence

✅ Audit run storage

✅ Python integrations

✅ Docker infrastructure

Planned:

⬜ Evaluation engine

⬜ Observability

⬜ Reporting

⬜ SaaS architecture

---

# Architectural Goal

Build a platform that allows organisations to evaluate AI systems with the same rigor that traditional QA teams apply to software systems.

The long-term objective is to create a repeatable, measurable and auditable quality assurance process for AI applications.