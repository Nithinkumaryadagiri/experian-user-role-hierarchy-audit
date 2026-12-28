# Salesforce User Role and Account Hierarchy Audit

Audit inactive users, orphan roles and broken account hierarchies so access and reporting structures stay accurate.

Synthetic learning project built to practise the target role skills. All data is synthetic; no employer, customer or personal data is used.

## Architecture

```mermaid
flowchart LR
  A[CRM extract] --> B[Validation and scoring]
  B --> C[Exception queue]
  C --> D[Human review and approval]
  D --> E[Reporting and audit log]
```

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Design notes

Standard library only, deterministic inputs, explicit decision rules and human review before any live CRM change. Tests cover the core calculation, an edge case and the decision or alert rule.

## Metrics and monitoring

In production I would log input completeness, exception rates, duplicate precision, allocation coverage, latency and review outcomes, compare rule versions on held out cases, and keep an audit trail before acting on automated recommendations.
