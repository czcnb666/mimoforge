import pytest
from mimoforge.project_writer import UnsafePathError, safe_join, write_files

def test_write_files(tmp_path):
    written = write_files(tmp_path, {"a/b.txt": "hello"})
    assert len(written) == 1
    assert (tmp_path / "a" / "b.txt").read_text(encoding="utf-8") == "hello"

def test_safe_join_rejects_escape(tmp_path):
    with pytest.raises(UnsafePathError):
        safe_join(tmp_path, "../bad.txt")
