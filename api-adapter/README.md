# {{ skill_name }}

TODO: describe which external API this skill adapts.

API-adapter skill scaffolded by `ageri skill init --template api-adapter`.

## What's here

- `boss.py` — hits `httpbin.org/get` as a placeholder demo. Replace `_call_api()` with the real request for your target service, and `_format_reply()` with the response shape that's useful to users.
- `skill.json` — passive skill (no slash command needed; gets routed by intent classification).
- `skill.defaults.properties` — non-sensitive defaults (base URL, request timeouts).
- `skill.properties.example` — per-install secrets template (API tokens).

## Auth pattern

Token-based auth: put `API_TOKEN=...` in `skill.properties` (gitignored, per-install). The scaffold reads it via `self._config["API_TOKEN"]` with `os.environ["API_TOKEN"]` as a fallback for CI / containerised runs.

Avoid putting credentials in `skill.defaults.properties` — that file ships inside the bundle and would leak the token to every install.

## Multi-skill pattern

If your skill exposes multiple operations (read / write / list / etc.), split them into commands declared in `skill.json` instead of branching on free-form text in `handle()`. See [`docs.ageri.ai`](https://docs.ageri.ai) for the command-mode skill pattern.
