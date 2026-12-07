# ADR-0008 — Deploy on ECS Fargate with Terraform; no Kubernetes for the MVP

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** `NFR-22` (no unproven scale claims); operator decision: full AWS

## Context

The candidate palette listed Kubernetes. For a solo builder at ~10 h/week, running Kubernetes is hours spent on cluster operations rather than on the product spine and the AI/eval showcase. The system is a small set of stateless services (Python monolith, Go monitoring, workers) plus managed Postgres, a broker, Cognito, and OpenFGA — which a simpler container runtime serves well. The operator committed to AWS and wants Infrastructure as Code.

## Decision

- Deploy containers on **AWS ECS Fargate** (Python monolith service, Go monitoring/KPI service, async workers).
- Managed building blocks: **RDS PostgreSQL**, **SNS/SQS or EventBridge**, **Cognito**, **OpenFGA** (container + its store), **IoT Core or Mosquitto** for MQTT, **Secrets Manager** for secrets.
- **Terraform** describes all of it (the IaC showcase and reproducibility).
- Keep services **12-factor and stateless** so Kubernetes remains a later lift if scale ever justifies it.

## Consequences

**Positive**
- Minimal ops: no control plane to run; Fargate handles the nodes.
- Terraform gives reproducible environments and the IaC story for the MBA.
- Stateless + managed backing services means the K8s migration path stays open.

**Negative / cost**
- Fargate is less flexible and can cost more per unit than tuned EC2/K8s at scale. Irrelevant at MVP scale; `NFR-22` forbids scale claims we have not load-tested anyway.

## How it stays swappable

Containers plus 12-factor config mean the same images run on EKS/Kubernetes later with no code change — only the deployment target and Terraform modules change.
