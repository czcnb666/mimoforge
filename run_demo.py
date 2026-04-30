from __future__ import annotations
from mimoforge.config import Settings
from mimoforge.pipeline import MimoForgePipeline

if __name__ == "__main__":
    idea = "Build a study timer and task tracker for graduate students"
    pipeline = MimoForgePipeline(Settings(provider="mock"))
    result = pipeline.run(idea, "outputs/demo_study_timer")
    print("Demo finished.")
    print(f"Output directory: {result['output_dir']}")
    print("\nGenerated file tree:\n")
    print(result["tree"])
    print("\nValidation summary:\n")
    print(result["validation"])
