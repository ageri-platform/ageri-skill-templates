"""{{ skill_name }} — external HTTP API adapter scaffold.

Bridges an external HTTP API into Ageri. Reads its base URL + auth from
config, makes requests via `httpx`, returns structured replies.
"""
import os
from typing import Any

import httpx

from ageri_sdk import (
    OrchestratorContext,
    SkillBase,
    SkillPermissions,
    SkillResult,
    Task,
)


class Skill(SkillBase):
    """Passive API-adapter skill scaffolded by
    `ageri skill init --template api-adapter`.

    Out of the box this hits a public 'is the API up?' endpoint to
    demonstrate the request shape. Replace `_call_api()` with the real
    request for your target service.

    Config lookup order:
      1. self._config (set by the skill loader from skill.properties)
      2. skill.defaults.properties (overridable per install)
      3. Hard-coded defaults below

    Authentication: prefer Bearer-style tokens in skill.properties
    (gitignored, per-install). Do NOT put secrets in
    skill.defaults.properties — they ship inside the bundle.
    """

    # Layer-1 validator requires all four class-level fields.
    name = "{{ skill_id }}"
    description = "TODO: describe which external API this skill adapts."
    version = "0.1.0-snapshot"
    intent_domain = "general"

    # No tool dependencies — just network access via httpx.
    permissions = SkillPermissions()

    async def handle(
        self, task: Task, ctx: OrchestratorContext,
    ) -> SkillResult:
        base = (self._config or {}).get("API_BASE_URL") or "https://httpbin.org"
        token = (self._config or {}).get("API_TOKEN") or os.environ.get("API_TOKEN", "")
        try:
            data = await self._call_api(base, token, task.message)
            return SkillResult(status="done", response=self._format_reply(data))
        except httpx.HTTPError as exc:
            return SkillResult(
                status="error",
                response=f"API call failed: {exc}",
            )

    async def _call_api(
        self, base: str, token: str, query: str,
    ) -> dict[str, Any]:
        """Replace with the real API call for your target service."""
        headers = {"Authorization": f"Bearer {token}"} if token else {}
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(f"{base}/get", headers=headers,
                                    params={"q": query})
            resp.raise_for_status()
            return resp.json()

    def _format_reply(self, data: dict[str, Any]) -> str:
        """Shape the API response into a user-readable reply."""
        return f"API responded: {data!r}"
