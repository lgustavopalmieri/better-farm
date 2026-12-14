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

## Addendum — the authentication boundary (post-acceptance, with the operator)

Recorded after the login/refresh slice. It does not change the decision above (Cognito behind
an OIDC port); it fixes _where_ the two halves of authentication live, so that a second inbound
protocol — or the agent calling use cases as tools — cannot bypass it.

- **Mechanism (validate the token → identity): an inbound-adapter concern, behind a
  `TokenVerifier` port** (`shared/identity`). The credential is transport-specific — an httpOnly
  cookie over HTTP, a `Bearer` header, gRPC metadata, the agent's session — so each adapter
  verifies in its own way. Real Cognito verifies the JWT offline against JWKS; the current
  in-memory stand-in introspects the opaque access token and resolves the identity from our DB
  by `idp_subject` (the `ix_users_idp_subject` index).
- **Result (the authenticated principal): a mandatory input to every protected use case.**
  `AuthenticatedIdentity` (`user_id`, `subject`, `email`, `name`) is produced by the adapter and
  passed into `execute(input, identity)` — symmetric with authorization, which consumes it. The
  use case is the single protocol-agnostic choke point that always knows who is calling (mirrors
  the andromeda reference, where the identity is "the output of authentication and the input to
  authorization").
- **The identity is account-independent (Model B).** A user may belong to several accounts with
  different roles, so the identity carries no `account_id`/`role`. The active account is chosen
  **per request** (path/header on resource routes); the role and the OpenFGA check are resolved
  there, for that account. `GET /me` lists the user's memberships so the UI can offer the picker.
- **Tenant isolation is NOT the authorization check alone.** If the OpenFGA `check` were the only
  gate, a logged-in user could reach another account's data via a forgotten check or an ungated
  read. Strong isolation is a lower, structural layer: each resource request binds its account,
  verifies the caller's **membership** in it, and sets Postgres **RLS** (ADR-0006) to that account
  so every query is scoped at the DB — cross-account rows invisible even if app code forgets.
  OpenFGA is the fine-grained "can you do THIS action" on top, within the tenant. (RLS + the
  membership gate are accepted but land with the first tenant-scoped resource feature; the
  identity/login/logout/me work exposes no cross-tenant resource.)
- **Private use cases extend `AuthenticatedUsecase`** — it owns `execute(input, identity)` →
  `handle` and only _requires_ an authenticated caller (authentication itself is done upstream by
  the adapter's `TokenVerifier`, never here). Resource actions extend **`AuthorizedUsecase`** (a
  subclass that adds the mandatory OpenFGA permission gate before `handle`, ADR-0004, over the
  request's account; the membership gate + RLS (ADR-0006) are the structural isolation), built
  with the first
  feature that needs a resource check. A feature fills in `handle` (and, for `AuthorizedUsecase`,
  its required permissions), never `execute`, so it cannot forget to authenticate/authorize.
  Self-actions like `logout` and `GET /me` need only authentication and stop at
  `AuthenticatedUsecase`.
- **Public/bootstrap features (`create`, `activate`, `login`, `refresh`) take no identity** and
  simply do not apply the auth dependency. There is deliberately **no "reject-if-cookie"
  middleware** (a logged-in browser legitimately carries cookies); optional request-shape
  hardening is `extra="forbid"` on the schemas, independent of auth.
- **First consumers:** `logout` (private — terminates the IdP/stand-in session and clears the
  cookies) and `GET /me` (private — returns the caller's own profile and the accounts they belong
  to with the role in each, so the UI decides what to render without trusting token claims). A
  richer "resources this user can act on" via OpenFGA `ListObjects` is deferred.
- **Open:** whether the real Cognito token carries `user_id` as a custom claim (stateless) or we
  resolve it from our DB by subject (the stand-in does the latter). Account and role are never in
  the identity/token — they are per request (Model B).
