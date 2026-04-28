from pathlib import Path

import pytest

from src.IO.reader import read_data
from src.IO.reader import validate_csv_file
from src.exceptions.exeptions import UnknownFileExtension
from src.model import Video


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


def test_read_data_reads_video_rows(tmp_path: Path) -> None:
    csv_file = tmp_path / "stats.csv"
    write_csv(
        csv_file,
        [
            "First video,18.2,35,45200,1240,4.2",
            "Second video,9.5,82,31500,890,8.9",
        ],
    )

    assert read_data([csv_file]) == [
        Video("First video", 18.2, 35, 45200, 1240, 4.2),
        Video("Second video", 9.5, 82, 31500, 890, 8.9),
    ]


def test_read_data_combines_multiple_files(tmp_path: Path) -> None:
    first_file = tmp_path / "stats1.csv"
    second_file = tmp_path / "stats2.csv"
    write_csv(first_file, ["First video,18.2,35,45200,1240,4.2"])
    write_csv(second_file, ["Second video,22.5,28,128700,3150,3.1"])

    result = read_data([first_file, second_file])

    assert [video.title for video in result] == ["First video", "Second video"]


def test_validate_csv_file_accepts_csv_extension() -> None:
    validate_csv_file(Path("stats.CSV"))


def test_validate_csv_file_rejects_non_csv_extension() -> None:
    with pytest.raises(UnknownFileExtension) as error:
        validate_csv_file(Path("stats.txt"))

    assert "Expected CSV file: stats.txt" in str(error.value)


def test_read_data_rejects_non_csv_file(tmp_path: Path) -> None:
    text_file = tmp_path / "stats.txt"
    text_file.write_text("not csv", encoding="utf-8")

    with pytest.raises(UnknownFileExtension):
        read_data([text_file])
