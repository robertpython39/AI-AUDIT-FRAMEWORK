# Folder Structure

## Purpose

This document describes the physical structure of the AI Audit Lab project and the responsibility of each folder.

The goal is to maintain a clean, scalable and predictable architecture.

---

# Root Structure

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

# clients/

Purpose:

Store customer-specific assets and configurations.

Examples:

```text
clients/

├── client-acme/
├── client-banking/
└── client-rag-demo/
```

Contents:

- prompts
- datasets
- configurations
- client reports

Future:

Multi-tenant SaaS separation.

---

# framework/

Purpose:

Core application code.

This is the main product.

Structure:

```text
framework/

config/
utils/
runner/
repositories/
services/
integrations/
evaluators/
reporters/
```

---

## framework/config

Purpose:

Configuration management.

Examples:

- database configuration
- model configuration
- environment configuration

Current Files:

```text
database.py
models.py
```

---

## framework/utils

Purpose:

Shared utility functions.

Current Files:

```text
db.py
```

Responsibilities:

- database connections
- helper functions

---

## framework/runner

Purpose:

Execution layer.

Responsibilities:

- prompt execution
- benchmark execution
- test execution

Examples:

```text
test_qwen.py
prompt_runner.py
```

---

## framework/repositories

Purpose:

Database persistence layer.

Responsibilities:

- store data
- retrieve data
- execute database operations

Current Repository:

```text
audit_runs_repository.py
```

Architecture Pattern:

Repository Pattern

---

## framework/services

Purpose:

Business logic layer.

Responsibilities:

- coordinate components
- execute audits
- orchestrate workflows

Current Service:

```text
audit_service.py
```

Architecture Pattern:

Service Layer

---

## framework/integrations

Purpose:

External service integrations.

Future Examples:

```text
ollama_client.py
openai_client.py
langfuse_client.py
```

---

## framework/evaluators

Purpose:

Response quality evaluation.

Future Responsibilities:

- correctness scoring
- faithfulness scoring
- hallucination detection

Technologies:

- DeepEval
- Custom Evaluators

---

## framework/reporters

Purpose:

Generate reports.

Future Outputs:

- HTML
- PDF
- CSV

---

# datasets/

Purpose:

Reusable prompt collections.

Examples:

```text
datasets/

banking/
support/
insurance/
ecommerce/
```

Benefits:

- benchmarking
- regression testing
- evaluation consistency

---

# reports/

Purpose:

Generated reports.

Structure:

```text
reports/

weekly/
monthly/
benchmark/
```

---

# experiments/

Purpose:

Safe experimentation environment.

Rule:

Experimental code should never be mixed with production framework code.

Examples:

```text
experiments/

postgres/
ollama/
deepeval/
ragas/
```

Current Usage:

- PostgreSQL tests
- Ollama tests

---

# docs/

Purpose:

Project documentation.

Structure:

```text
docs/

architecture/
setup/
business/
learning/
```

Responsibilities:

- architecture decisions
- installation guides
- roadmap
- business planning

---

# docker/

Purpose:

Infrastructure definitions.

Structure:

```text
docker/

postgres/
langfuse/
monitoring/
```

Responsibilities:

- container definitions
- environment deployment

---

# scripts/

Purpose:

Automation scripts.

Examples:

```text
scripts/

setup_env.py
export_reports.py
cleanup.py
```

---

# Architectural Rules

## Rule 1

Never place experimental code inside production folders.

Correct:

```text
experiments/
```

Wrong:

```text
framework/random_tests.py
```

---

## Rule 2

Database access belongs in repositories.

Correct:

```text
repositories/
```

Wrong:

```text
services/
```

---

## Rule 3

Business logic belongs in services.

Correct:

```text
services/
```

Wrong:

```text
runner/
```

---

## Rule 4

Configurations belong only in config.

Correct:

```text
config/
```

Wrong:

Hardcoded values inside source code.

---

# Current Status

Maturity Level:

```text
MVP 0.1
```

Implemented:

✅ config

✅ utils

✅ runner

✅ repositories

✅ services

✅ database integration

Planned:

⬜ evaluators

⬜ reporters

⬜ integrations

⬜ client management

⬜ SaaS architecture