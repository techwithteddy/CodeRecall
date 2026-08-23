# CodeRecall

> **Persistent Intelligence for AI Coding Agents**

CodeRecall is an open-source repository intelligence and engineering-memory layer designed to reduce repetitive repository exploration by AI coding agents.

Instead of repeatedly paying an LLM to rediscover the same files, dependencies, tests, Git history, architecture, and project decisions, CodeRecall performs deterministic repository inspection first and prepares focused context for whichever coding agent or model you choose.

## Why CodeRecall?

AI coding agents are powerful, but a significant amount of their context and agentic activity can be spent repeatedly:

- listing repository files;
- searching for symbols and references;
- locating tests;
- identifying dependencies;
- inspecting Git history and changes;
- finding configuration files;
- reconstructing architecture;
- rediscovering decisions from previous sessions.

CodeRecall is being built to move as much of that work as possible away from expensive AI reasoning and into deterministic tooling.

> **Never pay an LLM to discover what deterministic software can discover reliably.**

## The Idea

Traditional agent workflow:

```text
Task
  ↓
AI Agent
  ↓
Explore Repository
  ↓
Read Files
  ↓
Search Code
  ↓
Inspect Git
  ↓
Find Tests
  ↓
Reconstruct Context
  ↓
Reason
  ↓
Implement
```

CodeRecall's target workflow:

```text
Task
  ↓
CodeRecall
  ↓
Deterministic Repository Intelligence
  ↓
Focused Context Package
  ↓
AI Agent
  ↓
Reason
  ↓
Implement
```

The goal is simple:

**Use software for discovery. Use AI for reasoning.**

## Phase 1 — Repository Intelligence MVP

The first CodeRecall milestone focuses entirely on deterministic repository intelligence.

Phase 1 is designed to provide:

- repository inventory;
- Git intelligence;
- dependency discovery;
- test discovery;
- task-aware repository search;
- configuration discovery;
- structured JSON reports;
- focused context-package generation;
- GitHub Actions execution;
- zero LLM/API calls for repository inspection.

## Planned Architecture

CodeRecall is being designed as a standalone system rather than being tied to a single application, repository, IDE, or AI provider.

```text
                     CodeRecall
                         │
          ┌──────────────┼──────────────┐
          │              │              │
       Memory       Repo Intelligence   Context
          │              │              │
          └──────────────┼──────────────┘
                         │
                    Model Router
                         │
              ┌──────────┼──────────┐
              │          │          │
           Free AI    Open Model   Premium
                       / RunPod      Model
              │          │          │
              └──────────┼──────────┘
                         │
                    Coding Agents
                         │
                   GitHub Actions
                         │
                Test / Lint / Build
```

## Roadmap

CodeRecall is planned as an incremental build.

### Phase 1 — Repository Intelligence

Deterministic repository inspection and focused context generation.

### Phase 2 — Persistent Engineering Memory

Project state, decisions, failures, task history, and repository knowledge that survives individual AI conversations.

### Phase 3 — Intelligent Context Builder

Symbol indexing, dependency relationships, component mapping, retrieval, context ranking, and context budgets.

### Phase 4 — Agent Integration

Integration with coding environments and agent systems such as VS Code custom agents and MCP-compatible clients.

### Phase 5 — Model Router

Route tasks between available free, open, local, hosted, and premium models based on task requirements.

### Phase 6 — Open-Model Compute

Optional self-hosted or serverless coding models, including GPU-backed workers.

### Phase 7 — Agentic Development Loop

Controlled planning, implementation, testing, repair, review, and escalation workflows.

### Phase 8 — Optimization & Metrics

Measure context reduction, agent actions avoided, model performance, cost, latency, and task success.

## Core Development Principles

CodeRecall follows several design principles.

### 1. Deterministic First

If Git, Python, search, parsers, static analysis, tests, or other deterministic software can perform a task reliably, CodeRecall should prefer that over an LLM call.

### 2. Minimum Relevant Context

Coding agents should receive the smallest useful context required to solve a task rather than blindly ingesting an entire repository.

### 3. Model Independence

Repository intelligence and engineering memory should not belong to a particular AI provider.

Models should be replaceable.

### 4. Project Isolation

Knowledge from one repository should not accidentally contaminate another project's context.

### 5. Git as Source of Truth

CodeRecall should complement Git rather than attempt to replace it.

### 6. Measurable Efficiency

CodeRecall should eventually measure whether it is actually reducing:

- context size;
- unnecessary repository reads;
- agent tool calls;
- premium-model usage;
- development cost.

### 7. Human-Controlled Safety

Autonomous workflows should operate within explicit permissions, bounded retries, protected branches, and review requirements.

## Project Status

**Version:** `0.1.0-dev`

**Status:** Pre-alpha

**Current milestone:** Phase 1 — Repository Intelligence MVP

CodeRecall is under active development and is **not yet production-ready**.

Interfaces, schemas, configuration, and architecture may change during the pre-alpha period.

## Requirements

Current development targets:

- Python 3.11+
- Git
- GitHub
- GitHub Actions

Additional infrastructure will be introduced only when required by later phases.

## Development Setup

Clone the repository:

```bash
git clone https://github.com/techwithteddy/CodeRecall.git
cd CodeRecall
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Upgrade pip and install development dependencies:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

Run linting:

```bash
ruff check .
```

Run tests:

```bash
pytest
```

## Repository Structure

```text
CodeRecall/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── workflows/
├── config/
├── docs/
├── projects/
├── schemas/
├── scripts/
├── templates/
├── tests/
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── pyproject.toml
└── VERSION
```

The structure will evolve as CodeRecall moves through its development phases.

## Contributing

Contributions, bug reports, ideas, testing, and technical discussion are welcome.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

For security vulnerabilities, follow [SECURITY.md](SECURITY.md) instead of opening a public issue.

## Security

Do not publish credentials, private repository content, API keys, access tokens, or other sensitive information in CodeRecall issues, discussions, logs, or pull requests.

See [SECURITY.md](SECURITY.md) for vulnerability reporting guidance.

## License

CodeRecall is licensed under the [Apache License 2.0](LICENSE).

---

**CodeRecall — Stop paying AI to rediscover your repository.**