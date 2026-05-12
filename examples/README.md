# Examples

Canonical, more-than-minimal skill examples. Authors can copy any
example to `~/ageri/skills/local/<name>/` as a fuller starting point
than the templates above provide.

## Planned (not yet checked in)

- `invoice-extractor-style/` — browser-automation reference for
  extracting structured data from a web form. Demonstrates the
  `vision_focus_three_primitives`, the autocomplete-needs-event-dispatch
  framework workaround, and the type-don't-paste rule for form fields
  with client-side validation.
- `weather-api-style/` — API adapter with pagination + retries +
  graceful degradation when the upstream is rate-limited.
- `vision-click-style/` — desktop-GUI vision-click pattern (waits on
  Phase 5G for the cross-platform desktop recorder).

These examples illustrate generic patterns that apply across any
domain — pick the closest one to your own skill's shape, then adapt.
PRs that contribute new domain-agnostic examples are welcome.
