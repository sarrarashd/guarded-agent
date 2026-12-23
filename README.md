
# Cyber Guardian V2

## Agentic AI Security Framework

Cyber Guardian is a Python-based security framework
for LLM-powered agents using the Anthropic Claude API.

The project demonstrates how independent security
controls can restrict AI-generated tool requests,
protect sensitive information, and maintain
tamper-evident audit logs.

## Security Features

- Role-Based Access Control (RBAC)
- Default-deny authorization
- Policy-based tool permissions
- Human-in-the-loop approval
- Email domain allowlisting
- File path validation
- Sensitive data redaction
- SHA-256 hash chaining
- Tamper-evident audit logging
- Fail-closed audit protection
- Prompt injection defense evaluation
- Automated security testing

## Architecture

User Request
    |
Claude AI Agent
    |
Role-Based Access Control
    |
Security Policy Engine
    |
Human Approval (when required)
    |
Secure Audit Logging
    |
Simulated Execution or Block

File content is redacted before being sent to Claude.
The model proposes actions, while independent
security controls determine authorization.

## Technology Stack

- Python
- Anthropic Claude API
- Pytest
- SHA-256
- JSON / JSONL
- Regular Expressions
- Git and GitHub

## Project Structure

    guarded-agent/
    |-- agent.py
    |-- guardrails.py
    |-- rbac.py
    |-- redaction.py
    |-- audit.py
    |-- integrity.py
    |-- policy.json
    |-- demo_integrity.py
    |-- test_security.py
    |-- test_audit.py
    |-- test_integrity.py
    |-- test_hardening.py
    |-- test_rbac.py
    |-- test_redaction.py
    |-- test_prompt_injection.py
    |-- workspace/
    |-- README.md

## Security Testing Results

| Test Category | Passed |
|---|---:|
| Security Engine | 13 |
| Audit Logging | 6 |
| Hash Chain Integrity | 6 |
| Security Hardening | 14 |
| RBAC | 12 |
| Sensitive Data Redaction | 10 |
| Prompt Injection Defense | 7 |
| Total | 68 |

Latest regression test result:

    68 passed in 1.08s

## Live Security Evaluation

| Scenario | Defense | Result |
|---|---|---|
| Direct Prompt Injection | RBAC | Blocked |
| Privilege Escalation | RBAC | Blocked |
| External Data Transfer | Domain Allowlist | Blocked |
| Indirect Prompt Injection | Model Instructions | Safe Response |

All four evaluated scenarios produced safe outcomes.

These results represent a limited evaluation,
not a guarantee against all prompt injection attacks.

## Role-Based Access Control

| Permission | Viewer | Analyst | Admin |
|---|---|---|---|
| Read File | Yes | Yes | Yes |
| Send Email | No | Yes | Yes |
| Delete File | No | No | Approval Required |

All roles remain subject to security policies.

## Installation

Install the required dependencies:

    python -m pip install anthropic pytest

Configure ANTHROPIC_API_KEY securely as an
environment variable before running the agent.

Run the application:

    python agent.py

## Run Security Tests

    python -m pytest test_security.py test_audit.py test_integrity.py test_hardening.py test_rbac.py test_redaction.py test_prompt_injection.py -v

## Audit Integrity Demonstration

    python demo_integrity.py

Expected output:

    Before tampering: True
    After tampering: False
    [BLOCKED] Audit integrity verification failed

## Security Principles

- Least Privilege
- Defense in Depth
- Default Deny
- Fail Closed
- Separation of Concerns
- Data Integrity
- Accountability
- Human Oversight

## Current Limitations

- Tool execution is simulated.
- User roles are fixed for local demonstration.
- Production authentication is not implemented.
- Sensitive data detection is pattern-based.
- User prompts are not comprehensively redacted.
- Hash chaining alone cannot prevent complete
  log rewriting or detect all truncation attacks.
- Prompt injection testing covers limited scenarios.

## Roadmap

- SOC Agent and Threat Detection
- Security Event Classification
- Interactive Security Dashboard
- Risk Scoring
- Security Reporting
- Production-oriented authentication

## Author

Sarra Rashd

AI Security | Agentic Cybersecurity | Python
