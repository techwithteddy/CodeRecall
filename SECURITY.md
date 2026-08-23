# Security Policy

Security is important to CodeRecall because the project is designed to inspect source-code repositories and may eventually integrate with GitHub, development environments, orchestration systems, and AI model providers.

## Supported Versions

CodeRecall is currently pre-release software.

Until the first stable release, security fixes will target the latest development version.

| Version | Supported |
| --- | --- |
| Latest `0.1.x` development version | Yes |
| Older development snapshots | No |

CodeRecall is currently pre-alpha and should not yet be treated as production-ready software.

## Reporting a Vulnerability

Please **do not report security vulnerabilities through public GitHub issues, discussions, or pull requests**.

Use GitHub's private vulnerability reporting or Security Advisory mechanism for the CodeRecall repository when available.

A useful vulnerability report should include, where possible:

- a clear description of the issue;
- the affected component or file;
- reproduction steps;
- the expected security impact;
- affected versions or commits;
- relevant logs with sensitive information removed;
- suggested mitigation, if known.

Please avoid publicly disclosing exploit details until maintainers have had a reasonable opportunity to investigate and address the issue.

## Credentials and Secrets

CodeRecall repositories must never contain:

- API keys;
- access tokens;
- passwords;
- private keys;
- SSH private keys;
- cloud credentials;
- model-provider credentials;
- database passwords;
- `.env` files containing secrets;
- private authentication cookies;
- private repository credentials.

If a credential is accidentally committed, assume it has been compromised.

Removing the credential from the latest commit is **not sufficient**.

The credential should be revoked or rotated immediately.

## Repository Data

CodeRecall may process source-code repositories.

Contributors must not use private, confidential, proprietary, customer-owned, or otherwise restricted source code as public test fixtures.

Tests committed to the public repository should use:

- synthetic repositories;
- intentionally public repositories where licensing permits;
- minimal generated fixtures.

## Least Privilege

Integrations should receive only the permissions necessary for their specific task.

Examples:

- repository inspection should prefer read-only access;
- CI jobs should use minimal GitHub token permissions;
- write access should not be granted to read-only agents;
- production credentials should not be available to test workflows;
- autonomous agents should operate within explicit permission boundaries.

## Branch Protection

Important branches should use repository protection mechanisms where practical.

Automated agents should not bypass review and validation requirements simply for convenience.

## External Model Providers

Future CodeRecall versions may support external or self-hosted AI models.

Repository content should not be transmitted to an external model provider unless the user has explicitly configured that provider and understands the relevant privacy implications.

CodeRecall should make model-provider boundaries explicit rather than silently transmitting repository data.

## Logging

Logs should avoid containing:

- secrets;
- authentication headers;
- complete credentials;
- unnecessary private source code;
- sensitive environment variables.

Diagnostic information should be minimized to what is necessary for debugging.

## Dependencies

Dependencies should be kept reasonably current and monitored for known security issues.

Automated dependency tooling may be used to identify vulnerable dependencies.

## Security Design Principle

CodeRecall should treat repository access as a security boundary.

The general rule is:

> **Read only what is required, expose only what is required, and grant only the permissions required for the current operation.**

## Disclosure

After a vulnerability has been investigated and mitigated, maintainers may publish an advisory describing the issue, affected versions, and remediation.