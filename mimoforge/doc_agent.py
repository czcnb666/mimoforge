from __future__ import annotations
import json
from typing import Any

def generate_run_report(idea: str, plan: dict[str, Any], validation: dict[str, Any]) -> str:
    return f"""# MimoForge Run Report

## Input idea

{idea}

## Planned project

- App name: `{plan.get('app_name')}`
- App slug: `{plan.get('app_slug')}`
- Target users: {', '.join(map(str, plan.get('target_users', [])))}

## Agent workflow

1. Planner Agent created a structured project plan.
2. Code Agent generated a runnable Python mini project.
3. Doc Agent generated README and run instructions.
4. Test Agent executed local validation checks.
5. Trace Agent saved `agent_trace.jsonl` and token estimates.

## Validation summary

- Python compile check: `{validation.get('compile_status')}`
- Pytest check: `{validation.get('pytest_status')}`

## Full project plan

```json
{json.dumps(plan, ensure_ascii=False, indent=2)}
```
"""
