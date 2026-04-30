from __future__ import annotations
import json
import re
from typing import Any

def _slugify(text: str, default: str = "generated_app") -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "_", text).strip("_")
    return text[:40] or default

def _extract_json(text: str) -> dict[str, Any]:
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    start = text.find("{")
    end = text.rfind("}")
    if start >= 0 and end > start:
        return json.loads(text[start:end + 1])
    raise ValueError("Planner output did not contain valid JSON")

class PlannerAgent:
    def __init__(self, provider, trace_logger):
        self.provider = provider
        self.trace = trace_logger

    def run(self, idea: str) -> dict[str, Any]:
        prompt = f"""
USER_IDEA: {idea}

Create a concise JSON project plan for a small GitHub-ready Python project.
Return only JSON with these keys:
- app_name
- app_slug
- problem
- target_users
- features
- tech_stack
- files
- success_criteria
""".strip()
        system = "You are a strict software planning agent. Return valid JSON only."
        raw = self.trace.timed_call(
            step="planner",
            provider_name=self.provider.name,
            input_text=prompt,
            fn=lambda: self.provider.generate(prompt, system=system, temperature=0.1),
            meta={"idea": idea},
        )
        try:
            plan = _extract_json(raw)
        except Exception:
            slug = _slugify(idea)
            plan = {
                "app_name": slug.replace("_", " ").title(),
                "app_slug": slug,
                "problem": idea,
                "target_users": ["students", "independent developers"],
                "features": ["add item", "list items", "delete item"],
                "tech_stack": ["Python", "pytest"],
                "files": ["README.md", "src/main.py", "tests/test_main.py"],
                "success_criteria": ["runs locally", "has basic tests"],
            }
        plan.setdefault("app_slug", _slugify(plan.get("app_name", idea)))
        plan["app_slug"] = _slugify(str(plan["app_slug"]))
        return plan
