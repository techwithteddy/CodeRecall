from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_required_project_files_exist():
    required_files = [
        "README.md",
        "LICENSE",
        "VERSION",
        "pyproject.toml",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "SECURITY.md",
        ".gitignore",
        ".editorconfig",
    ]

    for relative_path in required_files:
        assert (ROOT / relative_path).is_file(), (
            f"Required project file is missing: {relative_path}"
        )


def test_version_matches_phase_one_development_version():
    version = (ROOT / "VERSION").read_text(encoding="utf-8-sig").strip()

    assert version == "0.1.0-dev"


def test_pyproject_is_valid_toml():
    import tomllib

    pyproject = ROOT / "pyproject.toml"

    with pyproject.open("rb") as file:
        data = tomllib.load(file)

    assert data["project"]["name"] == "coderecall"
    assert data["project"]["version"] == "0.1.0.dev0"