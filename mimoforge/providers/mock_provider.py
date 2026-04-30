from __future__ import annotations
import json
import re

def _slugify(text: str, default: str = "generated_app") -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "_", text).strip("_")
    return text[:40] or default

class MockProvider:
    """Deterministic provider for demos, tests, and offline use."""
    name = "mock"

    def generate(self, prompt: str, *, system: str = "", temperature: float = 0.2) -> str:
        idea = "student productivity helper"
        marker = "USER_IDEA:"
        if marker in prompt:
            idea = prompt.split(marker, 1)[1].strip().splitlines()[0].strip()
        slug = _slugify(idea)
        title = slug.replace("_", " ").title()
        plan = {
            "app_name": title,
            "app_slug": slug,
            "problem": "A lightweight local tool generated from a one-line user idea.",
            "target_users": ["students", "independent developers", "AI beginners"],
            "features": [
                "Create and store simple items",
                "List saved items",
                "Delete saved items by id",
                "Run from the command line without external services"
            ],
            "tech_stack": ["Python", "JSON file storage", "pytest"],
            "files": ["README.md", "requirements.txt", "src/main.py", "tests/test_main.py"],
            "success_criteria": [
                "Project can run with python src/main.py",
                "Core functions are covered by pytest",
                "README explains install and usage steps"
            ],
        }
        return json.dumps(plan, ensure_ascii=False, indent=2)
