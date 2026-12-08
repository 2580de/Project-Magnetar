from pathlib import Path


def test_core_packages_exist():
    root = Path(__file__).parents[1] / "src"
    for package in ("scanner", "spatial_solver", "ai_engine", "storage", "networking", "visualization"):
        assert (root / package / "__init__.py").is_file()
