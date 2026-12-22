# static-server

Static file contract: routing, content types, traversal rejection. Reference example for real projects — copy and adapt.

Run: `zepa run main.zp` (from this folder). Expected: one JSON line with `"example": "static-server"`, asserts pass.

Limitations: Contract only, no socket; host adapter owns HTTP. Not CI-proven until the gate runs in CI; syntax uses proven surface only (see zepa-samples).
