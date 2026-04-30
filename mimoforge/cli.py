from __future__ import annotations
import argparse
from pathlib import Path

from mimoforge.config import Settings
from mimoforge.pipeline import MimoForgePipeline

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="MimoForge: one-line idea to GitHub-ready project")
    parser.add_argument("--idea", required=True, help="One-line project idea")
    parser.add_argument("--output", default="outputs/generated_run", help="Output directory")
    parser.add_argument("--provider", default=None, help="mock or openai-compatible")
    return parser

def main() -> int:
    args = build_parser().parse_args()
    pipeline = MimoForgePipeline(Settings.from_env(), provider_override=args.provider)
    result = pipeline.run(args.idea, Path(args.output))
    print("MimoForge run finished.")
    print(f"Output directory: {result['output_dir']}")
    print("Generated files:")
    print(result["tree"])
    print("Validation:", result["validation"])
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
