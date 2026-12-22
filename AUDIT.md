# Real-world samples audit — P3 (base 5420fce, prepared, not pushed)

## Existing
- examples/*.zp single-file demos (hello/tasks/data/collections/advanced/
  error_handling/modules/testing) — no project-shaped samples (zepa.toml+README+test).
- frameworks/web: full contract starter (router/api/dto/database/auth/rate-limit/
  frontend) but framework-internal, deterministic no-socket, not user samples.
- Native SQLite: [database] manifest (driver=sqlite only), database plan/inspect/
  migrate CLI, migration ledger/checksums (database.rs); Zepa-side boundary is
  parameterized spec + DTO (database_adapter.zp), execution adapter-owned.
- File/JSON surface proven: read_text/write_text/from_json/json (examples/data.zp).

## Gaps vs plan §11-12
1. No todo CLI / JSON API / SQLite CRUD user samples with build+test instructions.
2. argv-driven CLI flow not pinned end-to-end (system_args exists in stdlib_system.rs;
   guest surface unverified) — todo sample uses fixed demo flow, marked limitation.
3. No real HTTP socket sample (host adapter boundary) — json-api is router contract.
4. No Zepa-code SQL execution sample (adapter-owned by design) — sqlite-crud is spec+DTO.

## This increment
examples/{todo-cli,json-api,sqlite-crud}/{zepa.toml,main.zp,README.md} +
scripts/bootstrap/verify_sample_projects.sh (run x2, marker, determinism,
ZEPA_BIN required — no false-green). bash -n clean; not run locally (standing
rule), first CI is proof. Wire into quality job after release assets; each
sample README states limitations + Rust-reference comparison = same gate
against seed binary later (differential tier).
