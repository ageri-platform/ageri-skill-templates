# {{ skill_name }}

TODO: describe the website / workflow this skill automates.

Browser-automation skill scaffolded by `ageri skill init --template browser-automation`.

## What's here

- `boss.py` — opens `example.com` and reads the page title as a placeholder demo. Replace `_open_and_read()` with your real workflow.
- `skill.json` — declares `browser` as a required tool and reserves a slash command (`/{{ skill_id }}`) so users can activate the skill in chat.
- `skill.defaults.properties` / `skill.properties.example` — config surface; fill in target URLs / selectors here.

## Persistent browser profile

The scaffold uses a named Playwright profile under `~/ageri/browser_profiles/{{ skill_id }}/` so login state (cookies, localStorage, 2FA prompts answered) survives between runs. First invocation on a fresh device may need interactive login — the SDK relays the prompt to the chat UI via the verification-request primitive.

## Patterns worth knowing

- **DOM-based verification** before vision-based — selectors are cheap and reliable; only fall back to vision when the page has dynamic IDs.
- **Type, don't paste, into PrimeNG / Angular autocompletes** — clipboard injection doesn't trigger framework validation.
- **Preserve source order** — when scraping tables, don't sort alphabetically. The order in the source often encodes information.

See [`docs.ageri.ai`](https://docs.ageri.ai) for the full SDK reference.
