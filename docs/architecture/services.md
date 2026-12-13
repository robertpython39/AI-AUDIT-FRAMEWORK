# Services Architecture

## Purpose

This document describes the service layer of AI Audit Lab.

Services contain business logic and orchestrate the interaction between:

- Models
- Repositories
- Evaluators
- Reporters
- External Integrations

Services should not contain database connection logic.

Services should not contain SQL queries.

Services act as the central coordinator of application workflows.

---

# Service Layer Architecture

```text
Controller / Runner
        │
        ▼
    Service Layer
        │
        ▼
 Repository Layer
        │
        ▼
   PostgreSQL
```

---

# Design Principles

## Rule 1

Services own business logic.

Example:

✅ Correct

```text
Run AI Audit
```

belongs in:

```python
audit_service.py
```

---

## Rule 2

Repositories own persistence logic.

Example:

✅ Correct

```text
Insert audit run
```

belongs in:

```python
audit_runs_repository.py
```

---

## Rule 3

Services coordinate repositories.

Example:

```text
Prompt
↓
Model Execution
↓
Save Response
↓
Return Result
```

---

# Current Services

## Audit Service

File:

```text
framework/services/audit_service.py
```

### Responsibility

Execute an AI audit run.

Current Workflow:

```text
Prompt
    ▼
Qwen 3.5
    ▼
Generate Response
    ▼
Store Audit Run
    ▼
Return Response
```

---

### Input

```python
prompt: str
```

---

### Output

```python
response: str
```

---

### Current Version

MVP 0.1

---

## Current Function

```python
run_audit(prompt)
```

---

### Responsibilities

- Execute prompt
- Measure execution time
- Store response
- Store metadata

---

# Planned Services

## Evaluation Service

Status:

Planned

### Purpose

Evaluate AI responses.

### Future Workflow

```text
Audit Run
    ▼
Evaluation Engine
    ▼
Score Calculation
    ▼
Store Evaluation
```

### Metrics

- Correctness
- Relevance
- Hallucination
- Faithfulness

---

## Dataset Service

Status:

Planned

### Purpose

Manage prompt datasets.

### Responsibilities

- Create dataset
- Import dataset
- Export dataset
- Version datasets

---

## Benchmark Service

Status:

Planned

### Purpose

Compare multiple models using the same datasets.

### Example

```text
Prompt
    ▼
Qwen
Llama
Phi
    ▼
Scores
```

---

## Reporting Service

Status:

Planned

### Purpose

Generate reports.

### Outputs

- HTML
- PDF
- CSV

---

## Client Service

Status:

Future

### Purpose

Manage customer information.

### Responsibilities

- Client creation
- Client isolation
- Client audit history

---

# Service Relationships

Current:

```text
Audit Service
    │
    ├── Ollama
    │
    └── Audit Runs Repository
```

---

Future:

```text
Audit Service
    │
    ├── Model Integration
    ├── Evaluation Service
    ├── Reporting Service
    └── Repository Layer
```

---

# Service Lifecycle

Current:

```text
Prompt
    ▼
Audit Service
    ▼
Qwen
    ▼
Response
    ▼
Database
```

Future:

```text
Prompt
    ▼
Audit Service
    ▼
Model
    ▼
Evaluation
    ▼
Score
    ▼
Database
    ▼
Report
```

---

# Architectural Rules

## Services Must

✅ Execute business logic

✅ Coordinate workflows

✅ Call repositories

✅ Handle application rules

---

## Services Must Not

❌ Execute SQL directly

❌ Manage database connections

❌ Contain hardcoded credentials

❌ Contain UI logic

---

# Current Status

Implemented

✅ Audit Service

Planned

⬜ Evaluation Service

⬜ Dataset Service

⬜ Benchmark Service

⬜ Reporting Service

⬜ Client Service

---

# Long-Term Goal

The service layer should become the orchestration engine of the entire AI Audit Platform.

Every AI audit operation should start and finish through a service responsible for executing a reliable and repeatable workflow.