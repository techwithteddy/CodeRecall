# Contributing to CodeRecall

Thank you for your interest in contributing to CodeRecall.

CodeRecall is an open-source project focused on persistent repository intelligence and efficient context delivery for AI coding agents.

Contributions of code, documentation, tests, bug reports, architecture ideas, and technical feedback are welcome.

## Development Philosophy

CodeRecall follows one central principle:

> **Never pay an LLM to discover what deterministic software can discover reliably.**

When implementing repository analysis or development automation, prefer deterministic mechanisms where practical.

Examples include:

- Git;
- filesystem inspection;
- search tools;
- parsers;
- AST analysis;
- dependency manifests;
- static analysis;
- test discovery;
- linters;
- GitHub Actions.

LLMs should primarily be used where reasoning, interpretation, generation, or judgment provides meaningful value.

## Development Workflow

The default branch is:

```text
main
```

Feature development should not normally happen directly on `main`.

Create a focused branch for each change.

Examples:

```text
feat/repo-inventory
feat/git-intelligence
feat/context-builder
fix/dependency-detection
fix/context-ranking
test/repo-inventory
docs/architecture
chore/ci
```

Keep branches and pull requests focused on one logical change whenever practical.

## Local Setup

Clone CodeRecall:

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

Install development dependencies:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Validation

Before submitting a pull request, run:

```bash
ruff check .
pytest
```

Changes should not intentionally introduce linting errors or failing tests.

New functionality should include appropriate tests where practical.

## Commit Messages

CodeRecall uses Conventional Commit-style messages.

Examples:

```text
feat: add repository inventory scanner
feat: add task-aware repository search
fix: handle repositories without git history
fix: ignore binary files during inspection
test: add dependency scanner coverage
docs: document phase 1 architecture
chore: update github actions configuration
refactor: simplify context package builder
```

Common prefixes include:

| Prefix | Purpose |
| --- | --- |
| `feat` | New functionality |
| `fix` | Bug fix |
| `docs` | Documentation |
| `test` | Tests |
| `refactor` | Internal restructuring |
| `chore` | Maintenance/tooling |
| `ci` | CI/CD changes |
| `perf` | Performance improvement |

## Pull Requests

A good pull request should:

- clearly explain the problem;
- describe the proposed solution;
- remain focused on the intended change;
- identify important risks or tradeoffs;
- include tests where appropriate;
- pass automated checks;
- update documentation when behavior changes;
- avoid unrelated refactoring.

Before submitting a pull request, verify that:

```bash
ruff check .
pytest
```

both pass locally where possible.

## Repository Intelligence Contributions

CodeRecall's repository-inspection layer should remain deterministic unless there is a clear reason otherwise.

A repository scanner should not make an external AI/API request simply to determine information that can be derived locally.

For example:

```text
Good:
Git → changed files

Good:
filesystem → repository inventory

Good:
parser → dependencies

Good:
ripgrep/search → text references

Good:
pytest → test result

Avoid:
LLM → "Please inspect the repository and tell me which files changed."
```

This separation is fundamental to CodeRecall's architecture.

## Dependencies

Avoid introducing dependencies unnecessarily.

When proposing a new dependency, consider:

- whether the Python standard library can solve the problem;
- maintenance status;
- security history;
- license compatibility;
- installation size;
- runtime cost;
- whether the dependency is needed at runtime or only during development.

## Tests

Bug fixes should include regression tests when practical.

New features should include tests covering their important behavior.

Tests should be:

- deterministic;
- isolated;
- reasonably fast;
- understandable;
- independent of paid APIs whenever possible.

Phase 1 tests must not require LLM or model-provider API access.

## Documentation

Update documentation when a change affects:

- public behavior;
- configuration;
- schemas;
- command usage;
- architecture;
- contributor workflow.

## Security

Never commit:

- passwords;
- API keys;
- access tokens;
- private keys;
- cloud credentials;
- `.env` files containing secrets;
- customer information;
- proprietary repository contents used during testing.

Use synthetic or intentionally public fixtures for repository-analysis tests.

Security vulnerabilities should be reported according to [SECURITY.md](SECURITY.md), not through public GitHub issues.

## Generated Files

Do not commit local caches, virtual environments, generated output, or IDE-specific files unless the project explicitly requires them.

The repository `.gitignore` defines the primary exclusions.

## Licensing

By contributing to CodeRecall, you agree that your contributions may be distributed under the project's Apache License 2.0.

## Questions and Ideas

For bugs and feature proposals, use the appropriate GitHub issue template.

For substantial architectural changes, opening an issue before implementing a large change is encouraged so the design can be discussed first.