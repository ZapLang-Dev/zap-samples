# markdown

Markdown subset to HTML: h1/h2/list/paragraph. Reference example for real projects — copy and adapt.

Run: `zepa run main.zp` (from this folder). Expected: one JSON line with `"example": "markdown"`, asserts pass.

Limitations: Subset only; no inline bold/link parsing, no HTML escaping yet. Not CI-proven until the gate runs in CI; syntax uses proven surface only (see zepa-samples).
