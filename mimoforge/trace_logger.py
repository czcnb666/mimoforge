from __future__ import annotations
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any
from mimoforge.token_meter import estimate_io

@dataclass
class TraceEvent:
    step: str
    provider: str
    input_tokens_est: int
    output_tokens_est: int
    total_tokens_est: int
    elapsed_sec: float
    status: str
    meta: dict[str, Any]

class TraceLogger:
    """JSONL trace logger for auditable Agent runs."""
    def __init__(self, trace_path: str | Path):
        self.trace_path = Path(trace_path)
        self.trace_path.parent.mkdir(parents=True, exist_ok=True)
        if self.trace_path.exists():
            self.trace_path.unlink()
        self.events: list[TraceEvent] = []

    def record(
        self,
        *,
        step: str,
        provider: str,
        input_text: str,
        output_text: str,
        elapsed_sec: float,
        status: str = "ok",
        meta: dict[str, Any] | None = None,
    ) -> None:
        usage = estimate_io(input_text, output_text)
        event = TraceEvent(
            step=step,
            provider=provider,
            input_tokens_est=usage.input_tokens,
            output_tokens_est=usage.output_tokens,
            total_tokens_est=usage.total_tokens,
            elapsed_sec=round(elapsed_sec, 3),
            status=status,
            meta=meta or {},
        )
        self.events.append(event)
        with self.trace_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(asdict(event), ensure_ascii=False) + "\n")

    def timed_call(self, *, step: str, provider_name: str, input_text: str, fn, meta: dict[str, Any] | None = None):
        import time
        started = time.perf_counter()
        try:
            output = fn()
            elapsed = time.perf_counter() - started
            self.record(step=step, provider=provider_name, input_text=input_text,
                        output_text=str(output), elapsed_sec=elapsed, status="ok", meta=meta)
            return output
        except Exception as exc:
            elapsed = time.perf_counter() - started
            self.record(step=step, provider=provider_name, input_text=input_text,
                        output_text=str(exc), elapsed_sec=elapsed, status="error", meta=meta)
            raise

    def render_token_report(self) -> str:
        total_in = sum(e.input_tokens_est for e in self.events)
        total_out = sum(e.output_tokens_est for e in self.events)
        total = sum(e.total_tokens_est for e in self.events)
        lines = [
            "# Token Usage Report", "",
            "> Approximate estimates only. Replace with provider-reported usage for production billing.", "",
            f"- Estimated input tokens: `{total_in}`",
            f"- Estimated output tokens: `{total_out}`",
            f"- Estimated total tokens: `{total}`", "",
            "| Step | Provider | Input est. | Output est. | Total est. | Elapsed | Status |",
            "|---|---:|---:|---:|---:|---:|---|",
        ]
        for e in self.events:
            lines.append(
                f"| {e.step} | {e.provider} | {e.input_tokens_est} | {e.output_tokens_est} | {e.total_tokens_est} | {e.elapsed_sec}s | {e.status} |"
            )
        return "\n".join(lines) + "\n"
