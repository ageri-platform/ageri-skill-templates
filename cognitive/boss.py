"""{{ skill_name }} — pure-LLM cognitive skill scaffold.

No external tools, no I/O. Composes a structured prompt, asks the LLM
via `ctx.agents.api()`, returns the result. Useful when the
"adapter" is a reasoning pattern rather than an external system.
"""
import json

from ageri_sdk import (
    OrchestratorContext,
    SkillBase,
    SkillPermissions,
    SkillResult,
    Task,
)


class Skill(SkillBase):
    """Passive cognitive skill scaffolded by
    `ageri skill init --template cognitive`.

    Out of the box this asks the LLM to summarise the user's message in
    one short sentence as a placeholder demo. Replace `_build_prompt()`
    and `_parse_response()` with your real reasoning pipeline.

    Pattern hint — when the LLM needs to return structured data, ask
    for strict JSON in the prompt AND parse leniently on receive (LLMs
    occasionally pad JSON with prose preambles or trailing notes; the
    helper below trims to the first `{`…last `}` window).
    """

    # Layer-1 validator requires all four class-level fields.
    name = "{{ skill_id }}"
    description = "TODO: describe the reasoning task this skill performs."
    version = "0.1.0-snapshot"
    intent_domain = "general"

    # No tools needed for pure reasoning skills.
    permissions = SkillPermissions()

    async def handle(
        self, task: Task, ctx: OrchestratorContext,
    ) -> SkillResult:
        prompt = self._build_prompt(task.message)
        try:
            raw = await ctx.agents.api(prompt)
        except Exception as exc:
            return SkillResult(
                status="error",
                response=f"LLM call failed: {exc}",
            )
        parsed = self._parse_response(raw)
        return SkillResult(status="done", response=parsed)

    def _build_prompt(self, user_message: str) -> str:
        """Compose the LLM prompt. Replace with your reasoning pattern."""
        return (
            "Summarise the following user message in ONE short sentence. "
            "Reply in strict JSON: {\"summary\": \"...\"}\n\n"
            f"User message: {user_message}"
        )

    def _parse_response(self, raw: str) -> str:
        """Lenient JSON parse — trims prose preambles / trailing notes."""
        cleaned = (raw or "").strip()
        first = cleaned.find("{")
        last = cleaned.rfind("}")
        if first >= 0 and last > first:
            cleaned = cleaned[first : last + 1]
        try:
            data = json.loads(cleaned)
            return data.get("summary") or raw.strip()
        except (json.JSONDecodeError, ValueError):
            return raw.strip()
