# zap-samples

Real-world sample projects for the [Zap programming language](https://github.com/hidecard/zap), maintained under the ZapLang-Dev organization.

> Status: prepared 2026-12-20, based on Zap v2.11.19 (B4 certified). Samples are not yet CI-proven in this repo; first CI run is the proof. Limitations are stated per sample — no fake claims.

## Samples

| Sample | What it shows | Known limitations |
|---|---|---|
| [examples/todo-cli](examples/todo-cli/) | CLI todo app, JSON persistence | argv CLI flow limited |
| [examples/json-api](examples/json-api/) | JSON API router contract (200/201/400/404/405) | contract-level, no real socket server yet |
| [examples/sqlite-crud](examples/sqlite-crud/) | SQLite CRUD, parameterized spec + DTO, `[database]` sqlite manifest | Zap-side SQL execution is adapter boundary |

Each sample: `zap.toml` + `main.zp` + `README.md` (build/run instructions + limitations).

## Run

```bash
zap run examples/todo-cli/main.zp
zap run examples/json-api/main.zp
zap run examples/sqlite-crud/main.zp
```

Requires Zap v2.11.19+ (build from source until native binary assets are published).

## Roadmap

- CLI todo → full argv flow
- JSON API → real HTTP server sample
- SQLite CRUD → real execution sample
- Config parser, Markdown processor, multi-module package app

## License

MIT
