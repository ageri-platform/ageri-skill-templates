# {{ skill_name }}

TODO: describe the reasoning task this skill performs.

Cognitive (pure-LLM) skill scaffolded by `ageri skill init --template cognitive`.

## What's here

- `boss.py` — asks the LLM to summarise the user's message in one sentence as a placeholder demo. Replace `_build_prompt()` and `_parse_response()` with your real reasoning pipeline.
- No external tools — just `ctx.agents.api(prompt)`.

## Patterns

**Strict-output prompting.** When the LLM needs to return structured data, ask explicitly for strict JSON in the prompt AND parse leniently on receive. The scaffold's `_parse_response()` already does the "trim to first `{` … last `}`" trick that handles LLM prose preambles.

**Runtime LLM as a routing layer.** Cognitive skills are often a thin wrapper around a well-crafted prompt — embedding user intent + agent persona + a structured ask. Keep the Python tiny; let the prompt do the work.

**Token budget.** Cognitive skills should be cheap. If your prompt body is >2K tokens, consider whether it could be split (preprocess → think → respond) or whether the heavy context belongs in `ctx.memory` instead.

See [`docs.ageri.ai`](https://docs.ageri.ai) for the cognitive-skill patterns reference.
