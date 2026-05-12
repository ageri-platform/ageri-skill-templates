"""{{ skill_name }} — TODO: describe what this skill does."""
from ageri_sdk import (
    OrchestratorContext,
    SkillBase,
    SkillPermissions,
    SkillResult,
    Task,
)


class Skill(SkillBase):
    """Minimal passive skill scaffolded by `ageri skill init`.

    Edit `handle()` to do something useful, then run:
        ageri skill test {{ skill_id }}

    When ready to share, bump `version` in skill.json from
    `0.1.0-snapshot` to `0.1.0` (or whatever release version you want),
    then:
        ageri skill pack ~/ageri/skills/local/{{ skill_id }}
        ageri skill upload <output.ags>
    """

    # Layer-1 validator requires all four class-level fields.
    name = "{{ skill_id }}"
    description = "TODO: describe what this skill does."
    version = "0.1.0-snapshot"
    intent_domain = "general"

    # Default permissions — safe-reads only, no writes. Tighten or
    # broaden once you know what your skill actually needs.
    permissions = SkillPermissions()

    async def handle(
        self, task: Task, ctx: OrchestratorContext,
    ) -> SkillResult:
        return SkillResult(
            status="done",
            response=f"Hello from {self.name}! You said: {task.message}",
        )
