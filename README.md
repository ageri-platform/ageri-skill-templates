# Ageri skill templates

Starter templates for Ageri skill authors. Consumed by `ageri skill init`.

## Quick start

```bash
# Register once (gives you a marketplace author id + persists it locally)
ageri skill author-register --id myhandle --namespace my.ageri.ai --name "My Name"

# Scaffold a new skill from a template
ageri skill init my-first-skill --template blank

# Validate it works
ageri skill test my-first-skill

# When ready, bump version + pack + publish
# (edit skill.json: version "0.1.0-snapshot" → "0.1.0")
ageri skill pack ~/ageri/skills/local/my-first-skill
ageri skill upload <output.ags>
```

## Templates

| Name | When to use |
|------|-------------|
| `blank` | Minimal passive skill — replies to a task. Pure starting point. |
| `browser-automation` | You want to script a website. Uses the SDK's `browser` tool. |
| `api-adapter` | You want to call an external HTTP API. Uses `httpx`. |
| `cognitive` | Pure LLM-reasoning skill — no external tools, just structured prompts. |

All four scaffold a working skill that passes `ageri skill test` out of the box. Edit `boss.py`, fill in `skill.defaults.properties` and `skill.properties.example`, then bump the version when you're ready to share.

## How the templates are used

The Ageri CLI's `ageri skill init <name> --template <type>` does the following:

1. Validate `<name>` against the skill-id regex (`^[a-z][a-z0-9-]{2,63}$`)
2. Fetch the template files from this repo (cached under `~/ageri/skills/_templates/`)
3. Substitute `{{ skill_id }}`, `{{ skill_name }}`, `{{ author_id }}`, `{{ author_name }}`, `{{ author_namespace }}` tokens
4. Write the result to `~/ageri/skills/local/<name>/`
5. Re-validate the rendered `skill.json` against the v1 manifest spec

When this repo is offline / unreachable, the CLI falls back to an in-package copy of the `blank` template so authors can still get started.

## Template variables

Every template file may use these `{{ token }}` substitutions:

| Token | Source | Example |
|-------|--------|---------|
| `skill_id` | `--name` argument (required) | `invoice-extractor` |
| `skill_name` | `--skill-name` flag (defaults to title-cased id) | `Invoice Extractor` |
| `author_id` | `--author-id` flag, or persisted profile | `alice` |
| `author_name` | `--author-name` flag, or persisted profile | `Alice Smith` |
| `author_namespace` | `--namespace` flag, or persisted profile, or `""` | `alice.ageri.ai` |

Unknown tokens (e.g. typos) are left in place so they're visible in the output — easier to spot than silently emptied. JSON object literals (`{ ... }`) are not affected; only the exact `{{ … }}` pattern is recognised.

## Contributing a new template

1. Fork this repo
2. Add a new top-level directory `your-template/` with the same files every template ships:
   - `skill.json` — manifest with `{{ … }}` tokens for the variable fields
   - `boss.py` — minimal working `SkillBase` subclass
   - `README.md` — quick description + edit instructions
   - `skill.defaults.properties` — non-sensitive defaults
   - `skill.properties.example` — required per-install overrides
3. Verify `ageri skill init test-name --template your-template && ageri skill test test-name` produces a clean Layer-1 pass
4. Open a PR — include screenshots of the `init → test` flow

The blank template is the canonical reference. Every other template should share the same five-file shape, just with different starter code.

## License

MIT — see [LICENSE](./LICENSE). Templates are MIT so anyone can use them as a starting point without attribution friction.

## Related

- [`docs.ageri.ai`](https://docs.ageri.ai) — full author guide + SDK reference
- [`ageri-platform/ageri`](https://github.com/ageri-platform/ageri) — the main platform repo
- [`skills.ageri.ai`](https://skills.ageri.ai) — the marketplace
