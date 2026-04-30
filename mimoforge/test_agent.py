from __future__ import annotations
import importlib.util
import py_compile
import sys
from pathlib import Path
from typing import Any

class TestAgent:
    def __init__(self, trace_logger):
        self.trace = trace_logger

    def run(self, output_dir: str | Path) -> dict[str, Any]:
        project_dir = Path(output_dir) / "generated_project"
        main_file = project_dir / "src" / "main.py"
        result: dict[str, Any] = {}

        # Compile check without spawning a subprocess. This keeps the demo stable
        # in restricted notebooks and CI containers.
        try:
            compile_cache = project_dir / "_compile_check.pyc"
            py_compile.compile(str(main_file), cfile=str(compile_cache), doraise=True)
            if compile_cache.exists():
                compile_cache.unlink()
            result["compile_status"] = "PASS"
            result["compile_output"] = "py_compile passed"
            self.trace.record(
                step="test_compile",
                provider="local-python",
                input_text=str(main_file),
                output_text=result["compile_output"],
                elapsed_sec=0.0,
                status="ok",
            )
        except Exception as exc:
            result["compile_status"] = "FAIL"
            result["compile_output"] = str(exc)
            self.trace.record(
                step="test_compile",
                provider="local-python",
                input_text=str(main_file),
                output_text=str(exc),
                elapsed_sec=0.0,
                status="error",
            )
            result["functional_status"] = "SKIPPED"
            return result

        # Lightweight functional check without subprocess/pytest.
        try:
            spec = importlib.util.spec_from_file_location("generated_main", main_file)
            if spec is None or spec.loader is None:
                raise RuntimeError("Could not load generated main.py")
            module = importlib.util.module_from_spec(spec)
            sys.modules["generated_main"] = module
            spec.loader.exec_module(module)

            tmp_db = project_dir / "_mimoforge_test_items.json"
            if tmp_db.exists():
                tmp_db.unlink()
            item = module.add_item("finish demo", tmp_db)
            items = module.list_items(tmp_db)
            deleted = module.delete_item(item["id"], tmp_db)
            if tmp_db.exists():
                tmp_db.unlink()

            # Clean import cache so the generated project tree stays GitHub-friendly.
            cache_dir = main_file.parent / "__pycache__"
            if cache_dir.exists():
                import shutil
                shutil.rmtree(cache_dir)
            assert item["id"] == 1
            assert items[0]["text"] == "finish demo"
            assert deleted is True
            result["functional_status"] = "PASS"
            result["functional_output"] = "add/list/delete check passed"
            # Keep pytest_status for users who expect a familiar test field.
            result["pytest_status"] = "GENERATED_NOT_RUN"
            result["pytest_output"] = "A pytest file was generated. The MVP demo runs a built-in functional check to avoid subprocess instability."
            self.trace.record(
                step="test_functional",
                provider="local-python",
                input_text=str(main_file),
                output_text=result["functional_output"],
                elapsed_sec=0.0,
                status="ok",
            )
        except Exception as exc:
            result["functional_status"] = "FAIL"
            result["functional_output"] = str(exc)
            result["pytest_status"] = "GENERATED_NOT_RUN"
            result["pytest_output"] = "A pytest file was generated, but built-in functional validation failed."
            self.trace.record(
                step="test_functional",
                provider="local-python",
                input_text=str(main_file),
                output_text=str(exc),
                elapsed_sec=0.0,
                status="error",
            )
        return result
