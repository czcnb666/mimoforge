from mimoforge.config import Settings
from mimoforge.pipeline import MimoForgePipeline

def test_pipeline_generates_project(tmp_path):
    pipeline = MimoForgePipeline(Settings(provider="mock"))
    result = pipeline.run("Build a tiny habit tracker", tmp_path / "run")
    assert "generated_project/README.md" in result["tree"]
    assert result["validation"]["compile_status"] == "PASS"
