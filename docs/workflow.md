# MimoForge Agent Workflow

MimoForge is intentionally small, but it follows a real Agent-style workflow rather than a single prompt.

## Step 1: Planner Agent

Input: one-line user idea.

Output: structured JSON project plan.

Responsibilities:

- identify the problem;
- infer target users;
- list MVP features;
- select a simple technical stack;
- define expected files;
- define success criteria.

## Step 2: Code Agent

Input: project plan.

Output: runnable mini project.

The MVP uses deterministic templates for reproducibility. This prevents the GitHub demo from failing because of unstable generated code. The planning step can still use MiMo or any OpenAI-compatible model backend.

## Step 3: Doc Agent

Input: project plan and generated files.

Output: README and run report.

## Step 4: Test Agent

Input: generated project.

Output: local validation summary.

Current checks:

- `python -m py_compile src/main.py`
- `pytest tests -q`

## Step 5: Trace Agent

Output:

- `agent_trace.jsonl`
- `token_usage_report.md`

The trace file makes the workflow auditable for demos and permission applications.
