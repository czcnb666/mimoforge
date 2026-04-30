from __future__ import annotations
from pathlib import Path
from typing import Any

from mimoforge.code_agent import generate_code_files
from mimoforge.config import Settings
from mimoforge.doc_agent import generate_run_report
from mimoforge.planner import PlannerAgent
from mimoforge.project_writer import render_tree, write_files
from mimoforge.provider_factory import build_provider
from mimoforge.test_agent import TestAgent
from mimoforge.trace_logger import TraceLogger

class MimoForgePipeline:
    def __init__(self, settings: Settings | None = None, provider_override: str | None = None):
        self.settings = settings or Settings.from_env()
        self.provider = build_provider(self.settings, provider_override)

    def run(self, idea: str, output_dir: str | Path) -> dict[str, Any]:
        output = Path(output_dir)
        output.mkdir(parents=True, exist_ok=True)
        trace = TraceLogger(output / "agent_trace.jsonl")

        planner = PlannerAgent(self.provider, trace)
        plan = planner.run(idea)

        files = generate_code_files(plan)
        written = write_files(output, files)
        trace.record(
            step="code_agent_write_files",
            provider="template-code-agent",
            input_text=str(plan),
            output_text="\n".join(str(p) for p in written),
            elapsed_sec=0.0,
            status="ok",
            meta={"file_count": len(written)},
        )

        validation = TestAgent(trace).run(output)
        run_report = generate_run_report(idea, plan, validation)
        write_files(output, {"run_report.md": run_report})
        (output / "token_usage_report.md").write_text(trace.render_token_report(), encoding="utf-8")
        tree = render_tree(output)

        return {
            "idea": idea,
            "output_dir": str(output),
            "plan": plan,
            "validation": validation,
            "tree": tree,
        }
