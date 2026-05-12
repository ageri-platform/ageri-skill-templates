"""{{ skill_name }} — browser-automation skill scaffold.

Drives a website end-to-end via the SDK's `browser` tool (Playwright
under the hood). Open the target site, perform actions, return results.
"""
from ageri_sdk import (
    OrchestratorContext,
    SkillBase,
    SkillPermissions,
    SkillResult,
    Task,
)


class Skill(SkillBase):
    """Interactive browser-automation skill scaffolded by
    `ageri skill init --template browser-automation`.

    Out of the box this opens example.com and reads the page title.
    Replace `_open_and_read()` with the real workflow.

    Persistent profile pattern: the SDK browser tool reuses a named
    Playwright profile under `~/ageri/browser_profiles/{{ skill_id }}/`
    so PIN / 2FA / cookies survive between runs. The first invocation
    in a fresh profile may require interactive login.
    """

    # Layer-1 validator requires all four class-level fields.
    name = "{{ skill_id }}"
    description = "TODO: describe the website / workflow this skill automates."
    version = "0.1.0-snapshot"
    intent_domain = "automation"

    # Declare which tools the skill needs. Without this, ctx.tools.X
    # arrives as None and fails at call time, not at skill load
    # (knowledge_skill_required_tools_gotcha).
    required_tools = ["browser"]

    # Browser tool needs to read user_facts (firstname, language) for
    # any UX-side prompts. Override per your skill's actual needs.
    permissions = SkillPermissions(
        read_user_facts=True,
    )

    # Slash command the user types to activate this skill in chat.
    slash_command = "{{ skill_id }}"
    input_mode = "command"

    async def handle(
        self, task: Task, ctx: OrchestratorContext,
    ) -> SkillResult:
        try:
            result = await self._open_and_read(ctx)
            return SkillResult(status="done", response=result)
        except Exception as exc:
            # Skills should never crash the orchestrator — return error
            # status with a user-readable message instead.
            return SkillResult(
                status="error",
                response=f"Failed to run {{ skill_name }}: {exc}",
            )

    async def _open_and_read(self, ctx: OrchestratorContext) -> str:
        """Open the target site + extract something. Replace with your
        actual workflow."""
        browser = ctx.tools.browser
        async with browser.session(profile="{{ skill_id }}") as session:
            await session.goto("https://example.com")
            title = await session.title()
            return f"Loaded example.com — page title: {title!r}"
