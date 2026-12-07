# ADR-0003 — Authentication via Cognito behind an OIDC port

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0004 (authorization is separate), `NFR-1` (tenancy), `NFR-17/18` (LGPD, secrets)

## Context

The MVP needs authentication (who the user is) for a multi-tenant web app with three roles. The operator committed to AWS and considered Keycloak. Authentication is a commodity: OIDC is a stable standard, so the identity provider should be replaceable without touching the domain. Keycloak is valuable to demonstrate but heavier to self-host for a solo builder; it is better treated as a later, drop-in alternative than as a Slice-0 cost.

**Authentication and authorization are different axes.** This ADR covers only authentication; authorization is ADR-0004.

## Decision

- Use **Amazon Cognito** as the OIDC identity provider for the MVP.
- Access it through an **OIDC port** in the Identity context; Cognito is one adapter. Keycloak is a future adapter — both speak OIDC, so switching is configuration, not a rewrite.
- Keep the **canonical user / tenant / membership graph in our own PostgreSQL** (Identity context). The IdP authenticates; it does **not** own the tenant/role graph. This keeps the IdP disposable.

## Consequences

**Positive**
- Fast path to working auth on AWS; MFA, hosted UI, and token issuance are managed.
- The domain depends on an OIDC port, not on Cognito, so Keycloak (or any OIDC IdP) plugs in later.
- Owning the user/tenant graph means no business data is trapped in the IdP.

**Negative / cost**
- Cognito's model has rough edges (customization limits); accepted for the MVP.

## Data migration plan (IdP swap readiness)

- The canonical identity data (users, tenants, memberships, roles) lives in our DB, so a swap moves **authentication only**, not business data.
- User migration between OIDC IdPs is scriptable (SCIM / bulk import). **Password hashes do not always port cleanly** between providers → plan for forced reset or a compatible-hash import at swap time.
- Secrets (IdP client secrets) live in AWS Secrets Manager / env, never in code or logs (`NFR-18`).
