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
  └─ provisions the owner's IdP (Cognito) credential via the OIDC port
  └─ issues an activation token (hashed at rest, short TTL) and asks the shared email service to send it
POST /accounts/activate {token, password}                        # sets the password IN the IdP
  └─ validate token → IdP.set_password + confirm → User=active, Membership stays active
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
    event/         event.py        #   DomainEvent base: event_name (past-tense fact) + occurred_at
    outbox/        outbox.py fake.py   #   EventOutbox port + InMemoryOutbox test double
    clock/         clock.py  fake.py   #   Clock port + FixedClock test double
    ids/           ids.py    fake.py   #   IdGenerator port + SequentialIdGenerator test double
    unit_of_work/  unit_of_work.py     #   generic UnitOfWork[TContext] port (one transaction)
    tests/         factories/ unit_of_work.py testcontainers/   #   builders + generic FakeUnitOfWork + Postgres container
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
        inbound/  http.py          #   HTTP handler + schema (shape validation) + wire — next
        outbound/postgres/         #   SQLAlchemy adapters (data-mapper: rows <-> entities)
          repositories.py          #     Account/User/Membership repositories
          outbox.py                #     writes the event row in the same transaction
          unit_of_work.py          #     wraps engine.begin(); exposes repos + outbox
          unit_of_work_integration_test.py   #   @pytest.mark.integration (Testcontainers)
        wire.py                    #   dependency injection — next
    user/        { entity.py }     #   User + UserId + UserStatus + IdpSubject + name constant
    membership/  { entity.py }     #   Membership + MembershipId + MembershipStatus
    role/        { entity.py }     #   Role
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
  `create_schema_and_tables` stays **test-only**; production runs `alembic upgrade head` as a
  CI/deploy job or an ECS one-off task / k8s Job (ADR-0008, 12-factor admin process), so N pods
  never race to migrate. Convenience: `pnpm --filter @better-farm/core migrate` (needs
  `DATABASE_URL`).
- **Next:** `inbound/http.py` (+ pydantic schema aggregating shape errors) and `wire.py`;
  then the listeners on `account.created` (IdP + OpenFGA tuple + activation-email slice).

## Open points to resolve

- **Context grouping**: the Identity & Access context is currently spread across sibling
  modules (`account`/`user`/`membership`/`role`) under `modules/`, rather than one
  `modules/identity/` folder as the overview §5 sketches. Decide whether to keep the flat
  per-entity layout or group them under an `identity/` context folder later.
- **Local IdP testing**: Cognito is LocalStack **Pro-only** (ADR-0011). We will use Cognito;
  the local-test approach (LocalStack Pro, an OIDC mock/Keycloak container, or a fake IdP
  adapter) is still to be decided.
- Whether to introduce a `shared` `Result` type instead of raising domain exceptions.
- Whether to exclude `*_test.py` from the built artifact (irrelevant while we deploy from
  source, not a published wheel).
