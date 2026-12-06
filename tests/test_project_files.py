
import ast
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

PYTHON_FILES = [
    "auth.py",
    "config.py",
    "dashboard.py",
    "logger.py",
    "main.py",
]


def test_python_files_exist():
    for filename in PYTHON_FILES:
        assert (PROJECT_ROOT / filename).is_file()


def test_python_files_have_valid_syntax():
    for filename in PYTHON_FILES:
        file_path = PROJECT_ROOT / filename
        source = file_path.read_text(encoding="utf-8")
        ast.parse(source, filename=filename)
