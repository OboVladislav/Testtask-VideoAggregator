import subprocess
import sys
from pathlib import Path


def write_csv(path: Path, rows: list[str]) -> None:
    path.write_text(
        "\n".join(
            [
                "title,ctr,retention_rate,views,likes,avg_watch_time",
                *rows,
            ]
        ),
        encoding="utf-8",
    )


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "src.main", *args],
        capture_output=True,
        check=False,
        text=True,
    )


def test_cli_prints_clickbait_report(tmp_path: Path) -> None:
    csv_file = tmp_path / "stats.csv"
    write_csv(
        csv_file,
        [
            "First video,18.2,35,45200,1240,4.2",
            "Best clickbait,25.0,22,254000,8900,2.5",
            "Good retention,21.0,55,54100,1320,4.8",
        ],
    )

    result = run_cli("--files", str(csv_file), "--report", "ClickBait")

    assert result.returncode == 0
    assert result.stderr == ""
    assert "Best clickbait" in result.stdout
    assert "First video" in result.stdout
    assert "Good retention" not in result.stdout


def test_cli_prints_error_for_unknown_report(tmp_path: Path) -> None:
    csv_file = tmp_path / "stats.csv"
    write_csv(csv_file, ["First video,18.2,35,45200,1240,4.2"])

    result = run_cli("--files", str(csv_file), "--report", "Unknown")

    assert result.returncode == 0
    assert result.stdout == ""
    assert "Unknown report: Unknown" in result.stderr


def test_cli_prints_error_for_missing_file(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.csv"

    result = run_cli("--files", str(missing_file), "--report", "ClickBait")

    assert result.returncode == 0
    assert result.stdout == ""
    assert "File not found:" in result.stderr


def test_cli_prints_error_for_empty_data(tmp_path: Path) -> None:
    csv_file = tmp_path / "empty.csv"
    write_csv(csv_file, [])

    result = run_cli("--files", str(csv_file), "--report", "ClickBait")

    assert result.returncode == 0
    assert result.stdout == ""
    assert "No data found" in result.stderr


def test_cli_prints_error_for_non_csv_file(tmp_path: Path) -> None:
    text_file = tmp_path / "stats.txt"
    text_file.write_text("not csv", encoding="utf-8")

    result = run_cli("--files", str(text_file), "--report", "ClickBait")

    assert result.returncode == 0
    assert result.stdout == ""
    assert "Expected CSV file:" in result.stderr
