# ADR-0009 — Edge (CloudFront + WAF + ALB) and layered rate limiting

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0008 (ECS), ADR-0005 (async backpressure); `NFR-9` (AI cost), `NFR-19` (latency/streaming), `NFR-1/2` (tenancy/roles)

## Context

The web channel is chat-centric and streams responses over **SSE**. Amazon API Gateway (REST) has a ~29 s integration timeout and handles SSE / long-lived connections poorly, so it is a bad fit for the interactive path. The system also needs two different kinds of throttling: coarse protection against anonymous floods/DDoS, and — more importantly here — protection against **AI-cost abuse**, where a single authenticated user can burn tokens and money (`NFR-9`). IP-based edge rules cannot see tenants or users, so they cannot do the cost-aware job.

## Decision

**Edge.** Put **CloudFront + AWS WAF** in front (CDN for the React assets, TLS, per-IP protection) and route to **ECS via an Application Load Balancer** (path-based routing to the Python and Go services). ALB supports SSE and WebSocket; API Gateway is **not** used in the MVP. API Gateway is deferred until a **public third-party API** (usage plans, API keys, per-key throttling) is actually needed.

**Rate limiting is layered**, because the problems differ:

1. **Edge / WAF — per IP.** Rate-based WAF rules on CloudFront/ALB for anonymous floods and DDoS. Managed, no code. Coarse: sees only IPs.
2. **Application — per tenant / user / route.** A `RateLimiter` **port** in the app, backed by a counter in Postgres (or Redis if added). This is the tenant-aware limit the edge cannot do.
3. **Agent budget guard — per tenant.** In the Conversation context: max concurrent agent runs and max tokens/cost per window per tenant, tied to the AI-cost budget (`NFR-9`). The async job queue (ADR-0005) also shapes load via backpressure.

## Consequences

**Positive**
- SSE/streaming works end to end; latency and observability stay in our control (`NFR-19`).
- Protection is both anonymous-flood-aware (edge) and tenant/cost-aware (app + agent) — the two jobs each have the right layer.
- Managed edge (CloudFront/WAF) means little operational burden.

**Negative / cost**
- Two rate-limiting mechanisms to reason about and tune.
- The application limiter needs a counter store and careful key design (tenant + user + route).

## How it stays swappable

The edge is infrastructure config (Terraform), so adding API Gateway later for a public API is additive. The `RateLimiter` is a port (Postgres ↔ Redis) and the budget guard lives in the agent context, so neither leaks into the domain.
