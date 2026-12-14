# Account module — model & decisions

> Living design note for the Identity & Access context (module folder `account`).
> It records the decisions behind the create-account slice so a future specialized
> backend agent + skills have one written source of truth. Promote stable parts to an
> ADR under `architecture/00-ADR-mvp-definition/` when they settle.

Anchors: PRD `FR-1`, scope `S1`, roles `02-mvp-prd.md` P3; ADR-0003 (Cognito/OIDC),
ADR-0004 (OpenFGA), ADR-0005 (outbox), ADR-0006 (RLS), NFR-1/NFR-2.

## Domain model (minimum sufficient for the MVP)

Three aggregates = the canonical user/tenant/membership graph (our DB is canonical; the
IdP is an adapter). **Entities are pure data — interfaces, no methods.** Building and
validation live in the feature that owns the operation; aggregates carry only fields.

- **Account** (= tenant). The isolation boundary. Fields: `id`, `name`, `status`,
  `created_at`. **Account and Tenant are one concept** (decided) — a separate layer pays
  nothing in the MVP.
- **User**. A person/identity. Fields: `id`, `email` (unique, global), `name`, `status`
  (`pending_activation | active | disabled`), `idp_subject?`, `created_at`.
  **No password** — the IdP owns it (ADR-0003).
- **Membership**. Binds `User × Account → Role`. Fields: `id`, `account_id`, `user_id`,
  `role`, `status`, `created_at`. Unique per `(account_id, user_id)`.

**Why Membership exists** (not just multi-tenant): a role is a property of the
_relationship_, not of the user. Both are in MVP scope — several users in one account
(owner + family) and one user in several accounts (the P3 technical collaborator across
farms, ADR-0004's future direction). It is the canonical mirror of the OpenFGA tuple
`(user, role, account)`.

Roles (`Role`): `owner`, `family_member`, `technical_collaborator`. The first user of a
new account is always `owner` (`rules.FOUNDING_ROLE`).

## Create-account flow (decided)

```
POST /accounts {account_name, owner_email, owner_name}          # public bootstrap, no password
  └─ one transaction: Account + User(pending_activation) + Membership(owner) + outbox(account.created)
  └─ 201 immediately
[listener on account.created] (idempotent, NFR-6):
  └─ issues a single-use, high-entropy activation token; stores ONLY its SHA-256 hash (short TTL)
  └─ emails a welcome message with a button → {web}/activate?token=<raw>  (raw token only in the email)
POST /activate {token, email, password, password_confirmation}  # the set-password step
  └─ the TOKEN authorizes (selects the user via hash(token)); the email is a confirmation that
     must match the token's user — the form email NEVER selects the account (no takeover)
  └─ saga with compensation: provision Cognito credential (→ subject) · write OpenFGA owner tuple
     · DB tx last (consume token + User=active + bind idp_subject). A later failure rolls back the
     earlier external writes.
```

### Events and the outbox (the relationship, made explicit)

- An **event** is a record of a fact that already happened; its name is past tense
  (`account.created`). It carries a typed **payload** with the data a consumer needs.
- The **outbox** is not the event — it is the reliable delivery mechanism. The use case
  appends the event to the outbox **in the same DB transaction** as the state change, so
  both commit atomically (no dual-write). A relay later publishes outbox rows to the broker.
- A **listener/consumer** reacts to the event. "Invite the owner" (provision the IdP
  credential, send the email) is that reaction — it is _not_ part of the event's name, which
  is why the event is `account.created`, not "owner invited".

Decisions baked in:

1. **"Fire an event" = write to the transactional outbox** in the same transaction, not a
   direct broker publish (avoids the dual-write bug — ADR-0005).
2. **IdP provisioning happens in the listener**, not in the request — keeps external calls
   off the critical path. The DB user is the canonical record (status `pending`).
3. **Invitation email is ours, not Cognito's.** A **shared email/notification service**
   (event-driven, behind an `EmailSender` port) sends the branded activation link and will
   be reused for later notifications (alerts, "plan ready", reminders). Cognito stays the
   authenticator; it just does not send the email. Token: single-use, hashed, TTL,
   rate-limited confirm endpoint.
4. **Authorization**: the initial registration is a **public bootstrap** endpoint (no
   tenant/subject yet — protected by edge rate limiting + email verification). Only the
   later "invite another member into an existing account" is OpenFGA-gated (owner only).

## Activation slice (decided & built)

The secure set-password flow. Decisions, each resolving a real choice:

- **The emailed secret authorizes, not the form.** We email a single-use, high-entropy
  token (`secrets.token_urlsafe(32)`) and store **only its SHA-256 hash** — a DB leak yields
  no usable token. `/activate` finds the user by `hash(token)`; the typed email is a
  **confirmation that must match** the token's user, never the selector (rejected the earlier
  "email + hash-of-email" shape — it allowed account takeover). SHA-256 (not bcrypt) is right
  because the token is already 256 bits of entropy; bcrypt guards low-entropy passwords, which
  are the IdP's job, never ours.
- **Issue on the event, set on the request.** The `account.created` listener (in the relay
  worker) issues + stores the token and emails the link. The user sets the password at
  `POST /activate`. The listener **replaces** any outstanding unused token on redelivery, so
  at-least-once converges on one valid token (the latest emailed link) while only the hash is
  ever stored. (The listener moved from the `create` feature to the new `activate` feature —
  issuing the token is the activation capability's own concern.)
- **Three systems, one saga with compensation.** `/activate` writes to Cognito (credential),
  OpenFGA (owner tuple), and Postgres (user active + token consumed). Order: provision identity
  → grant ownership → **DB commit last** (the most reliable, atomic step). A later failure
  compensates the earlier external writes (delete the credential / the tuple). The DB `consume`
  is conditional (`WHERE consumed_at IS NULL`, row-count guarded) and Cognito's email-uniqueness
  naturally blocks a double activation. Granular errors: invalid (400) · expired (410) · already
  used / already active (409) · email mismatch (400); provider faults → 502.
- **Cognito is an in-memory stand-in for now (no SDK).** Behind the `IdentityProvisioner` port
  in `shared/identity`, the adapter in `platform/identity` keeps credentials in a **process-level
  store** — the account lives while the HTTP process is up and is gone on restart (acceptable:
  there is no login yet). Activation, and soon login + refresh, all run in the HTTP process and
  share this store; the relay worker never touches it. Swapping in real Cognito replaces the
  adapter only. (Login + refresh — the reference's `token-exchange` + `session-auth` ports — are
  the next slice.)
- **OpenFGA is real now (ADR-0004).** Behind the `AuthorizationProvider` port in
  `shared/authorization` (write/delete/check/batch-check tuples), the `platform/authorization`
  adapter uses the **synchronous** `openfga-sdk` for the **data plane only** (check/write). The
  store + model are created by an **admin step** (`core.provision_openfga`, run once per
  environment like `alembic upgrade head`, never per pod); pods pin the store (`OPENFGA_STORE_ID`,
  stable per environment) and use its **latest** model, creating/writing nothing on boot
  (ADR-0004/ADR-0008). The model is versioned in git (`MODEL_VERSION`); CI applies a new version
  via the job when that file changes.
  MVP model: `type user`, `type account` with `owner` and the `can_*` account permissions it
  implies (farm-resource hierarchy arrives with those features). An **in-memory fake PDP**
  (`shared/authorization/fake.py`) backs the fast unit tests; the real adapter has its own
  Testcontainers integration tests (`openfga/openfga`), mirroring the reference.

## Layer layout convention (for the whole service)

One aggregate per module; the Identity & Access context is split across sibling modules
(`account`, `user`, `membership`, `role`) that may import each other in-process (same
context, not separate contexts). Features live under the module that owns the operation.

Philosophy follows the andromeda reference: **entities are pure-data interfaces (no
methods)**; behavior lives in the feature; shared/platform split; events + listeners.

```
src/core/
  shared/                          # reusable across ALL modules; each concept = its own folder
    errors/        errors.py       #   DomainError base (root of every domain error)
    value_objects/ email/          #   domain value objects (Email, ...). A VO is domain data,
                                   #   distinct from the ports/base types below. Email is the one
                                   #   VO WITH behavior, because it becomes a service later (decided)
    event/         event.py handler.py   #   DomainEvent base (produce) + EventRecord/EventHandler (consume)
    notifications/ email.py fake.py   #   EmailSender port + InMemoryEmailSender test double
    outbox/        outbox.py fake.py   #   EventOutbox port + InMemoryOutbox test double
    clock/         clock.py  fake.py   #   Clock port + FixedClock test double
    ids/           ids.py    fake.py   #   IdGenerator port + SequentialIdGenerator test double
    http/          response.py         #   ApiResponse envelope + ok()/fail() builders
    unit_of_work/  unit_of_work.py     #   generic UnitOfWork[TContext] port (one transaction)
    tokens/        tokens.py hashing.py fake.py secrets_generator.py   #   secret-token gen port + SHA-256 hash
    identity/      provisioning.py errors.py fake.py   #   IdentityProvisioner port (+ IdentityError) + fake
    authorization/ authorization.py types.py relations.py errors.py fake.py   #   PDP port + tuples + in-memory fake
    tests/         factories/ unit_of_work.py testcontainers/   #   builders + generic FakeUnitOfWork + Postgres/OpenFGA containers
  modules/
    account/                       # Account aggregate (the tenant) + its features
      entity.py                    #   Account + AccountId + AccountStatus + name constants — DATA ONLY
      features/create/
        domain/                    #   pure, no I/O
          types.py                 #     Input/Output DTOs + AccountRegistration result
          events.py                #     AccountCreated extends DomainEvent + make_account_created()
          errors.py                #     granular errors (one per violation)
          rules.py                 #     use-case rules (founding role)
          create.py                #     register_account(): validate + build entities + event
          create_test.py
        application/               #   usecase (orchestration) + its ports
          interfaces.py            #     repositories + transactional unit-of-work ports
          usecase.py               #     CreateAccountUsecase: build → persist + outbox, atomically
          usecase_test.py
        inbound/http/              #   HTTP adapter
          schema.py                #     pydantic request/response (shape validation -> 422)
          routes.py                #     POST /accounts; try/except -> response_mapper
          response_mapper.py       #     success() + map_error() (domain/outbound -> status + envelope)
          wire.py                  #     Depends: builds the use case from app.state.engine
          routes_integration_test.py   #   @pytest.mark.integration (TestClient + Postgres)
        outbound/postgres/         #   SQLAlchemy adapters (data-mapper: rows <-> entities)
          repositories.py          #     Account/User/Membership repositories
          outbox.py                #     writes the event row in the same transaction
          unit_of_work.py          #     wraps engine.begin(); exposes repos + outbox
          unit_of_work_integration_test.py   #   @pytest.mark.integration (Testcontainers)
      features/activate/           # the secure set-password slice (mirrors create's layering)
        domain/                    #   types (ActivationRequest/Result, IssuedActivationToken),
                                   #   rules (TTL, password length), granular errors, tokens.py
                                   #   (issue_activation_token: raw + SHA-256 hash + expiry)
        application/               #   interfaces (token/owner repos + UoW; shared identity/authz
                                   #   ports) + ActivateOwnerUsecase (the provision→authorize→commit saga)
        inbound/http/              #   POST /activate: schema (422, password match), routes,
                                   #   response_mapper (granular 400/409/410 + 502), wire
        inbound/events/            #   account_created_listener.py — issues + hashes + stores the
                                   #   token and emails the link (the activation capability's own
                                   #   reaction; moved here from create) + wire + delivery test
        outbound/postgres/         #   token repo (find_by_hash/consume), owner repo
                                   #   (find_for_activation/activate), token_issuer (replace+insert), UoW
    user/        { entity.py }     #   User + UserId + UserStatus + IdpSubject + name constant
    membership/  { entity.py }     #   Membership + MembershipId + MembershipStatus
    role/        { entity.py }     #   Role
  platform/http/                   # the HTTP server (generic) + its composition
    app.py                         #   create_app(engine, routers): state.engine + error handlers + routers
    errors.py                      #   app-wide error handlers (422 / HTTP / 500) -> envelope
    routes/                        #   route registration PER MODULE + the aggregator (composition)
      health.py  account.py        #     each imports its feature router(s) and mounts them
      __init__.py                  #     ALL = (health.register, account.register) — the module list
  platform/events/                 # event delivery (ADR-0005): one folder per adapter
    outbox/outbox_relay.py         #   OutboxRelay(engine, publisher).run_* (publisher injected = DI)
    sns/sns_event_publisher.py     #   EventPublisher adapter: outbox row -> SNS (boto3, client injected)
    sqs/sqs_event_consumer.py      #   SqsEventConsumer: poll SQS -> route event_name -> listener
    handlers.py                    #   build(engine): event_name -> listener registry (the aggregator)
  platform/notifications/          #   EmailSender adapters (dev: logging; SMTP later)
  platform/identity/               #   IdentityProvisioner adapter: in-memory Cognito stand-in (process store) + wire
  platform/authorization/          #   AuthorizationProvider adapter: OpenFGA (sync SDK) + model + wire
  platform/config.py               # DATABASE_URL, OPENFGA_API_URL/STORE_NAME, ACTIVATION_BASE_URL (12-factor)
  main.py / relay.py / consumer.py # the 3 process entrypoints (composition roots) at the package root
  platform/database/postgres/      # the DB is platform; Postgres is explicit here
    metadata.py                    #   the single shared MetaData + schema names + naming convention
    tables/                        #   table definitions by context (not one-per-module)
      identity.py                  #     accounts/users/memberships (schema identity)
      outbox.py                    #     outbox (schema platform)
    engine.py                      #   create_db_engine
    migration.py                   #   make_alembic_config(url) — the runner tests + ops reuse
    alembic.ini                    #   migrations config (paths via %(here)s, ini-relative)
    migrations/                    #   env.py + versions/ (the versioned history)
    migrations_integration_test.py #   upgrade/downgrade round-trip + `alembic check` (no drift)
```

The Testcontainers fixture (`shared/tests/testcontainers/`) builds the schema with
`alembic upgrade head`, so feature integration tests run against the production schema.

Conventions:

- **Entities are pure data (no methods)** — the feature that owns an operation does the
  building and validation. Name-length constants live with their entity (pure data, like the
  reference's `*.roles.ts`); `Email` owns its own format/length because it becomes a service.
- **Tests are co-located** next to the code they cover as `*_test.py` (no mirrored `tests/`
  tree). `pytest` discovers them via `testpaths = ["src"]`. Pure-data entities have no unit
  test; the behavior tests live in the feature.
- **`core/shared/` holds everything reusable across modules**, with **one folder per
  concept** (so each can grow more files). Each `__init__.py` re-exports its public names, so
  consumers import `from core.shared.event import DomainEvent`.
- **Test reuse, by scope.** A fake of a _shared port_ lives next to the port (`fake.py`:
  `FixedClock`, `SequentialIdGenerator`, `InMemoryOutbox`) — no duplication across test files.
  Generic test helpers and data builders live in `shared/tests/` (the generic `FakeUnitOfWork`,
  `factories/` builders, and later `testcontainers/`). A _feature's_ repository contracts stay
  feature-local and narrow (ISP: create needs only `add` + `email_exists`), so their fakes stay
  with the feature's tests; only the generic UoW _shape_ is shared, the typed context is not.
- **A domain event extends the shared `DomainEvent` base** (`event_name` past-tense fact +
  `occurred_at`) and adds its own flat fields; a feature's `events.py` has the concrete event
  and a `make_*` factory. The name is `account.created`.
- **Validation is layered**: the inbound schema (pydantic, later) validates shape and
  aggregates errors; the domain throws **granular typed errors**, one per violation, failing
  on the first. No aggregated `FieldViolation` in the domain.
- **Errors live where the behavior is** — in the feature's `domain/errors.py` (all subclass
  `shared.errors.DomainError`). Pure-data entities raise nothing, so they have no errors file.
- **Input/Output DTOs** are named `<Feature>Input` / `<Feature>Output` (not "Command").
- **Feature layering** = `domain` (pure) · `application` (usecase + its ports) · `inbound` ·
  `outbound`. Reusable ports (`Clock`, `IdGenerator`, `EventOutbox`) live in `shared`;
  feature-specific ports (repository, IdP) live in `application`. The pure method stays
  I/O-free — **uniqueness is I/O, so the use case checks it** (and raises
  `EmailAlreadyRegistered`), not the domain; ids and time come from the `IdGenerator`/`Clock`
  ports.

## Build status

- **Done:** pure-data entities (`account`, `user`, `membership`, `role`); the shared `Email`
  value object; the full domain layer of `create` (types, rules, granular errors, flat event
  - factory, `register_account`); the **application layer** — `CreateAccountUsecase` + its
    ports (repositories + a transactional unit of work) — which builds (domain), checks email
    uniqueness, persists account+owner+membership, and appends `account.created` to the outbox,
    all in one transaction. Co-located unit tests (12 passing).
- **Decisions in the use case:** synchronous (FastAPI runs it via threadpool; async can be
  adopted at the adapter boundary later); the unit of work is a **context manager** (commit on
  clean exit, rollback on error); create-account is a **public bootstrap** (no authz check);
  IdP provisioning and the OpenFGA owner tuple are **listener reactions** to `account.created`
  (off the transaction, no dual-write).
- **Done (outbound):** SQLAlchemy Core tables (schema-per-context: `identity` + `platform`),
  the Postgres repositories, the outbox adapter (event -> row, same transaction), and the
  `SqlAlchemyCreateAccountUnitOfWork` (wraps `engine.begin()`). Integration tests run the real
  use case against a **Testcontainers Postgres** whose schema is built by **running the real
  Alembic migrations** (dev/prod parity, ADR-0011) — the testcontainers fixture does
  `alembic upgrade head`, not `create_all`. 4 integration tests pass: persists the graph +
  outbox; duplicate email rolls back; the DB unique index is the guard even without the
  pre-check; and the migrations apply, match the metadata (`alembic check` = no drift), and
  reverse cleanly.
- **Safety at the DB, performance via indexes** (your rule): uniqueness is enforced by the DB
  — `uq_users_email` and `uq_memberships_account_user` — and the repository **translates a
  unique violation into `EmailAlreadyRegistered`**, so a race still fails as a clean 409, not a 500. The `email_exists` check is only the friendly pre-check. Indexes for performance:
  `ix_memberships_user_id` (user → accounts reverse lookup) and `ix_outbox_published_at` (relay
  polling). Names are deterministic (naming convention) so migrations are stable.
- **Decisions (outbound):** SQLAlchemy **Core** (not ORM models) so entities stay pure data
  (data-mapper in the repositories); **psycopg3**, synchronous. Integration tests sit behind the
  `integration` marker (`pnpm --filter @better-farm/core test:integration`), out of the fast
  unit loop (ADR-0011).
- **Migrations (Alembic), run as a separate step — never per-pod/boot.** Everything lives
  under `platform/database/postgres/` (the DB is platform; Postgres is explicit): `alembic.ini`
  (paths via `%(here)s`, so it is cwd-independent), `migrations/env.py` (reads `DATABASE_URL`,
  `target_metadata` = our tables) + the first migration (`86707eee064b`, autogenerated then
  edited to create the `identity`/`platform` schemas).
  Migrations are the single way to build the schema (no `create_all`); production runs
  `alembic upgrade head` as a CI/deploy job or an ECS one-off task / k8s Job (ADR-0008,
  12-factor admin process), so N pods never race to migrate. Convenience:
  `pnpm --filter @better-farm/core migrate` (needs `DATABASE_URL`).
- **Done (inbound + server) — the feature is complete and runnable.** `inbound/http/`:
  pydantic `schema.py` (shape -> 422, aggregated), `routes.py` (`POST /accounts`, maps
  `EmailAlreadyRegistered` -> 409 and other `CreateAccountError` -> 422), `wire.py` (a FastAPI
  `Depends` that builds the use case from `app.state.engine`). **HTTP server in
  `platform/http/`**: `create_app(engine, modules)` holds the engine on `app.state` and
  **registers each module**; a module (`modules/account/http.py`) **registers its features'**
  routers. `main.py` is the composition root (`core.main:app`). Verified by HTTP integration
  tests (TestClient + Postgres: 201 / 409 / 422) and a live `uvicorn` smoke test. Full suite:
  **19 passing** (12 unit + 7 integration).
- **Response envelope (app-wide):** every response is `{"error": bool, "data"?: ...,
"errorMessage"?: ...}` — success carries `data`, failure carries `errorMessage`. Builders
  `ok()`/`fail()` live in `shared/http/response.py`. **Each feature owns a `response_mapper.py`**
  that maps its domain/outbound errors to a status (`EmailAlreadyRegistered` -> 409, other
  `CreateAccountError` -> 422); the route is a thin `try/except` that calls it. Cross-cutting
  cases are enveloped by app-wide handlers in `platform/http/errors.py`: request-shape
  validation -> 422 (aggregated field messages), framework `HTTPException` -> its status,
  anything unexpected -> 500 (logged). (`/health` stays a plain liveness payload.)
- **Composition lives in platform; modules stay pure.** The registration glue is **not** in the
  module folder — it is the composition layer in `platform`. Route registrars per module live in
  `platform/http/routes/<module>.py` (each imports the feature's `APIRouter`); the aggregator
  `platform/http/routes/__init__.py` (`ALL`) is the explicit module list; `create_app` is generic
  and just mounts the registrars it is given. Event listeners are registered the same way in
  `platform/events/handlers.py`. Entrypoints live at the package root — `main.py` (HTTP,
  `core.main:app`), `relay.py` (`core.relay`), `consumer.py` (`core.consumer`) — three composition
  roots that wire modules to platform; the adapters they wire sit in `platform/events/<adapter>/`.
  A module folder (e.g. `modules/account/`) therefore holds only domain + feature
  slices, no framework wiring. Adding a feature = add its router/listener in the module's
  platform registrar; adding a module = add it to the aggregator.
- **Done (outbox delivery) — the pattern is closed end-to-end.** The write side (usecase
  appends the event in the transaction) now has its read side: an **outbox relay**
  (`platform/events/outbox_relay.py`) polls `WHERE published_at IS NULL`, dispatches each event
  through an **in-process dispatcher** (`platform/events/dispatcher.py`, event name -> handlers),
  and marks `published_at` on success; on handler failure the row stays pending (retried →
  at-least-once, so handlers are idempotent). The relay runs as a **separate worker**
  (`core.worker`, `pnpm --filter @better-farm/core worker`), never in the HTTP server. The
  first listener (`AccountCreatedListener`) reacts to `account.created` by emailing the owner
  through a shared **`EmailSender`** port (`shared/notifications/`, dev adapter logs; SMTP
  later) — the reusable notification seam. Events are registered by module, mirroring HTTP:
  `modules/account/events.py` `register(dispatcher)`. Verified by unit tests, an integration
  test (usecase writes -> `relay.run_once()` -> email sent + row published), and a live smoke
  (HTTP + worker). Full suite: **27 passing**.
- **Done (activation slice) — set-password is complete end-to-end.** New shared capabilities:
  `shared/tokens` (secret-token port + SHA-256 hashing), `shared/identity` (`IdentityProvisioner`
  port + `IdentityError` + fake), `shared/authorization` (`AuthorizationProvider` PDP port +
  tuples + relations + in-memory fake). New adapters: `platform/identity` (in-memory Cognito
  stand-in, process-level store) and `platform/authorization` (**real OpenFGA**, sync SDK,
  store/model provisioned by an admin step, not the lifespan). New table `identity.activation_tokens` (hash unique, TTL,
  `consumed_at`) + Alembic revision `a1f4c9d2e7b8` (migration drift-checked). New feature
  `modules/account/features/activate/`: the `account.created` listener now issues + hashes +
  stores the token and emails the link (replacing the welcome-only listener, moved out of
  `create`); `POST /activate` runs the provision → authorize → DB-commit saga with compensation.
  Verified by unit tests (token issue, listener, usecase happy-path + each granular error +
  saga rollback, authz fake, identity adapter) and integration tests (OpenFGA adapter against a
  real server; `/activate` end-to-end against Postgres with the fake PDP + isolated identity;
  activation-token delivery through the real relay wiring). Full suite: **59 passing**, lint clean.
- **Done (dev infra + SMTP + async broker) — delivery is now outbox -> SNS -> SQS -> consumer.**
  Dev stack in `infra/dev/` (Compose: Postgres+pgvector, OpenFGA, Mailpit, LocalStack SNS/SQS) via
  `pnpm stack:up`. `SmtpEmailSender` (-> Mailpit) sits behind the `EmailSender` port, selected by
  `EMAIL_SENDER` (default `logging`, dev uses `smtp`). **The in-process dispatcher was removed**:
  the relay now publishes each outbox row through an injected `EventPublisher` port
  (`SnsEventPublisher` — swap to Kafka = a new adapter + one line in `relay.py`) and stays a
  separate process; a new **consumer process** (`core.consumer`) polls SQS, routes
  `event_name` -> listener (`handlers.build`), and deletes on success (handler failure leaves the
  message -> SQS redrive -> DLQ; at-least-once, idempotent listeners). `boto3` added. Verified by
  unit (fake AWS clients), Testcontainers LocalStack integration (publish->SQS, consume->listener,
  full loop `account.created`->token), and a live e2e smoke (POST /accounts -> relay -> SNS -> SQS
  -> consumer -> activation email in Mailpit). Entrypoints live at the package root
  (`main.py`/`relay.py`/`consumer.py`) and the event adapters are split by folder
  (`platform/events/{outbox,sns,sqs}/`; the `worker` script was renamed to `relay`). Full suite:
  **73 passing** (43 unit + 30 integration), ruff clean, `alembic check` no drift.
- **Done (OpenFGA provisioning as an admin step) — out of the pod lifespan.** The store + model
  bootstrap moved from the HTTP lifespan to `core.provision_openfga` (admin entrypoint at the
  package root, `pnpm provision:openfga`), run once per environment like migrations: it
  resolves/creates the store, writes the model (versioned in git via `MODEL_VERSION`), and prints
  `OPENFGA_STORE_ID` (stable per environment) — pods use the store's **latest** model, so no
  model_id is pinned. The data-plane adapter is now pure (client pinned to the store, no
  create/write on boot); pods read only `OPENFGA_STORE_ID`, so N pods never race to create a store
  or pile up model versions. The
  provisioning logic is in `platform/authorization/provisioning.py` (unit-tested with a fake
  client); the Testcontainers fixture provisions-then-pins, so integration tests exercise the real
  provisioning. Full suite: **75 passing** (45 unit + 30 integration), ruff clean.
- **Next (login slice):** login + refresh **in-memory** (the reference's `token-exchange` +
  `session-auth` ports) so the app is usable after activation — same process store as the
  in-memory Cognito. Later: real Cognito + OpenFGA pins via env. (Done since: SMTP `EmailSender`
  -> Mailpit, and the async broker — outbox -> SNS -> SQS -> consumer — replacing the in-process
  dispatcher.)
- **Done (login + refresh slice) — session issuance end-to-end, in-memory IdP, tokens in
  httpOnly cookies.** New shared `Authenticator` port (`shared/identity/authentication.py`):
  `authenticate(Credentials)` + `refresh(refresh_token)` -> `AuthenticatedSession(subject, tokens)`;
  the `subject` (IdP `sub`) links to `users.idp_subject`. Login/refresh are **IdP authentication +
  our active-user gate**: Cognito only authenticates; the rule that a non-active (e.g. disabled)
  user may not sign in is **ours**, read from our DB by subject (`UserNotActive` -> 403). Order is
  **authenticate -> check status**, so a wrong password never reveals whether the account exists;
  a user disabled after login is blocked at the next refresh (session revocation via the gate).
  Pure reads use a **read-only unit of work** (`engine.connect()`, no write tx); new index
  `ix_users_idp_subject` (migration `b7e2a4c9d1f3`) backs the lookup. **Tokens are delivered as
  httpOnly cookies, never in the body** (an XSS flaw cannot read the session): access cookie
  `Path=/`, refresh cookie `Path=/refresh` by default (so the browser only sends it when
  refreshing); the body carries only `{token_type, expires_in}`. `POST /refresh` reads the refresh
  cookie (no body); a missing cookie is a 401. Cookie policy
  (`Secure`/`SameSite`/domain/refresh TTL/path) is config (`shared/http/cookies.py`, `COOKIE_*` /
  `REFRESH_COOKIE_MAX_AGE` / `REFRESH_COOKIE_PATH`); the refresh path is config so a deployment that
  serves refresh under a prefix (e.g. `/api/refresh`) still scopes the cookie to it. The in-memory
  authenticator
  stand-in shares the provisioner's process `_CREDENTIALS` store and mints opaque tokens
  (`secrets.token_urlsafe`); real Cognito swaps the adapter only. **Follow-up:** when real Cognito
  lands, disabling a user should also disable the Cognito user so `authenticate` fails upstream
  (today a disabled user's tokens are minted then discarded, never returned). login and refresh
  are **two independent slices** (per-feature repos/UoW/errors/inbound duplicated on purpose,
  slice independence). Full suite: **101 passing** (60 unit + 41 integration), ruff clean,
  `alembic check` no drift.
- **Done (authentication boundary + logout + `/me`) — private routes carry an identity; logout
  revokes and clears the cookies; `/me` lists the caller's accounts.** The boundary (ADR-0003
  addendum): `AuthenticatedIdentity` (`user_id`, `subject`, `email`, `name`) is
  **account-independent** (Model B — a user may be in several accounts with different roles) and a
  **mandatory input to every protected use case** (protocol-agnostic) — the output of
  authentication and the input to authorization. New `TokenVerifier` port (`shared/identity`): the
  stand-in introspects the opaque access token to a `subject` and resolves the **user** from our
  DB by `idp_subject` (the `ix_users_idp_subject` index); real Cognito will verify the JWT offline
  against JWKS. HTTP edge: the `require_identity` dependency (`shared/http`) turns the access cookie
  into the identity, and an app-wide handler maps `MissingAccessToken`/`InvalidAccessToken` → 401;
  public routes simply do not declare it. Private use cases extend `AuthenticatedUsecase`
  (`shared/usecase`: requires the identity, `execute(data, identity)` → `handle`); `AuthorizedUsecase`
  (adds the OpenFGA gate over the request's account) is deferred to the first resource feature.
  **Tenant isolation is not the authz check alone**: resource requests will bind the account, verify
  membership, and set Postgres RLS (ADR-0006) so the DB scopes every query — OpenFGA is fine-grained
  on top; both land with the first resource feature. `logout` (private): `sign_out(subject)` on the
  `Authenticator` port revokes the subject's sessions in the stand-in, and `POST /logout` clears both
  cookies — **server-side revocation**, proven e2e. `/me` (private, `features/me`): a read-only UoW
  lists the caller's own memberships (`memberships ⋈ accounts` by `user_id`) →
  `{ user, memberships: [{account_id, account_name, role}] }`, the UI's source for the account
  picker without trusting token claims. Follow-ups: real Cognito (JWT/JWKS + `GlobalSignOut`),
  claims-vs-DB resolution of `user_id` (account/role are per-request), and the RLS + membership gate
  with the first resource feature. Full suite: **117 passing** (68 unit + 49 integration), ruff
  clean, `alembic check` no drift.

## Open points to resolve

- **Context grouping**: the Identity & Access context is currently spread across sibling
  modules (`account`/`user`/`membership`/`role`) under `modules/`, rather than one
  `modules/identity/` folder as the overview §5 sketches. Decide whether to keep the flat
  per-entity layout or group them under an `identity/` context folder later.
- **Local IdP testing**: resolved for now — an **in-memory Cognito stand-in** behind the
  `IdentityProvisioner` port (`platform/identity`, process-level store, no SDK). It also carries
  the upcoming login/refresh in-memory. The real Cognito adapter (SDK, or LocalStack Pro /
  Keycloak for local tests) replaces this adapter when we wire real authentication.
- Whether to introduce a `shared` `Result` type instead of raising domain exceptions.
- Whether to exclude `*_test.py` from the built artifact (irrelevant while we deploy from
  source, not a published wheel).
