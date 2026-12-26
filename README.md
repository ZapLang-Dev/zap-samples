# zepa-samples

Real-world sample projects for the [Zepa programming language](https://github.com/hidecard/zepa), maintained under the ZepaLang-Dev organization.

> Status: prepared 2026-12-20, based on Zepa v2.11.19 (B4 certified). Samples are not yet CI-proven in this repo; first CI run is the proof. Limitations are stated per sample — no fake claims.

## Samples

| Sample | What it shows | Known limitations |
|---|---|---|
| [examples/todo-cli](examples/todo-cli/) | CLI todo app (add/list/done/remove), JSON persistence | command via `TODO_CMD`/`TODO_ARG` env vars (no argv forwarding yet) |
| [examples/json-api](examples/json-api/) | JSON API router contract (200/201/400/404/405) | contract-level, no real socket server yet |
| [examples/sqlite-crud](examples/sqlite-crud/) | SQLite CRUD, parameterized spec + DTO, `[database]` sqlite manifest | Zepa-side SQL execution is adapter boundary |

Each sample: `zepa.toml` + `main.zp` + `README.md` (build/run instructions + limitations).

## Run

```bash
zepa run examples/todo-cli/main.zp
zepa run examples/json-api/main.zp
zepa run examples/sqlite-crud/main.zp
```

Requires Zepa v2.11.19+ (build from source until native binary assets are published).

## Roadmap

- CLI todo → full argv flow
- JSON API → real HTTP server sample
- SQLite CRUD → real execution sample
- Config parser, Markdown processor, multi-module package app

## License

MIT
