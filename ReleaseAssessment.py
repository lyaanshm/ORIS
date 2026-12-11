from dataclasses import dataclass, field
from typing import Any

from centre_error import ValidateError


@dataclass
class ReleaseAssessment:  #[R1] Classes & objects 
    """Evaluates whether an animal is ready for release.""" #[R10] Code organisation 

    animal: Any
    min_skill: int
    results: str = "Pending"
    _assessed: bool = field(default=False, repr=False)

    def __post_init__(self) -> None: #[R2] Constructors & state  #[R8] Exception handling 

        if self.animal is None:
            raise ValidateError("An animal is required for release assessment.")
        if (
            not isinstance(self.min_skill, int)
            or isinstance(self.min_skill, bool)
            or self.min_skill < 0
        ):
            raise ValidateError("min_skill must be a non-negative integer.")
        if not isinstance(self.results, str) or not self.results.strip():
            raise ValidateError("results must be a non-empty string.")

    def _get_skill_level(self) -> int:
        skill = getattr(self.animal, "skill_level", 0)
        if isinstance(skill, bool) or not isinstance(skill, (int, float)):
            return 0
        return int(skill)

    def _get_health_status(self) -> str:
        status = getattr(self.animal, "health_status", "")
        if callable(status):
            status = status()
        return str(status).strip().lower()

    def evaluate(self) -> str:
        skill_level = self._get_skill_level()
        health = self._get_health_status()
        ready_attr = getattr(self.animal, "is_ready_for_release", None)

        if callable(ready_attr):
            ready = bool(ready_attr())
        elif isinstance(ready_attr, bool):
            ready = ready_attr
        else:
            ready = skill_level >= self.min_skill and health in {"healthy", "fit", "ready"}

        if ready and skill_level >= self.min_skill:
            self.results = "Eligible for Release"
        else:
            self.results = "Not Ready for Release"

        self._assessed = True
        return self.results

    def generate_report(self) -> str:
        if not self._assessed:
            self.evaluate()

        animal_name = getattr(self.animal, "name", str(self.animal))
        skill_level = self._get_skill_level()

        return (
            f"Release Assessment Report\n"
            f"Animal: {animal_name}\n"
            f"Skill Level: {skill_level} (Required: {self.min_skill})\n"
            f"Status: {self.results}"
        )