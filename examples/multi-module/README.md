# multi-module

import util/report modules, shared scope. Reference example for real projects — copy and adapt.

Run: `zepa run main.zp` (from this folder). Expected: one JSON line with `"example": "multi-module"`, asserts pass.

Limitations: Import inlining, shared global scope; keep modules beside main. Not CI-proven until the gate runs in CI; syntax uses proven surface only (see zepa-samples).
