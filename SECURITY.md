# Security Policy

`microsaas-hub` takes the security, reliability, and safety of autonomous AI agent workflows seriously. As an orchestration system managing venture decisions and data schemas, ensuring zero malicious prompt injection, zero path traversal, and zero secret exposure is paramount.

---

## Supported Versions

Security updates are actively maintained for the following versions:

| Version | Supported | Notes |
| :--- | :--- | :--- |
| `1.0.x` (main) | :white_check_mark: | Active release branch |
| `< 1.0` | :x: | Unsupported prototype snapshots |

---

## Reporting a Vulnerability

If you discover a security vulnerability or execution boundary flaw within `microsaas-hub`:

**Please DO NOT open a public GitHub issue.** Public issues disclose vulnerabilities before a remediation patch can be verified.

Instead, please report security concerns via:
1. **GitHub Private Vulnerability Reporting:** Navigate to the **Security** tab of the repository and select **Report a vulnerability**.
2. **Security Contact:** Email security concerns to `security@example.com` (maintainer security alias).

### What to Include in Your Report

To help us triage and resolve the issue quickly, please provide:
- Description of the vulnerability or security flaw.
- Step-by-step instructions or minimal reproducible test case.
- Potential impact (e.g., unauthorized file mutation, filesystem boundary escape, credential leakage).
- Affected environment, Python version, OS, and agent harness (e.g., Antigravity, Claude Code, Codex).
- Proposed fix or mitigation, if available.

### Response Timelines & SLA

- **Initial Acknowledgment:** Within 48 hours of report submission.
- **Triage & Severity Assessment:** Within 5 business days.
- **Patch & Advisory Release:** Coordinated with the reporter before public disclosure.

---

## Security Architecture & Threat Model

`microsaas-hub` operates under strict security boundaries:
1. **Zero External Dependencies:** Scripts rely exclusively on the Python standard library, eliminating third-party supply chain risks.
2. **Deterministic Read-Only Audits:** Repository verifications analyze schemas and files without executing arbitrary network code.
3. **No Network Telemetry:** `microsaas-hub` transmits zero telemetry, code excerpts, or credentials to external servers.
