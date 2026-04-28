from pathlib import Path

from src.IO.reader import read_data
from src.IO.writer import prepare_data
from src.reports.reports import get_report


def test_build_clickbait_report_from_csv_file(tmp_path: Path) -> None:
    csv_file = tmp_path / "stats.csv"
    csv_file.write_text(
        "\n".join(
            [
                "title,ctr,retention_rate,views,likes,avg_watch_time",
                "First video,18.2,35,45200,1240,4.2",
                "Best clickbait,25.0,22,254000,8900,2.5",
                "Good retention,21.0,55,54100,1320,4.8",
            ]
        ),
        encoding="utf-8",
    )

    data = read_data([csv_file])
    report = get_report("ClickBait")
    result = prepare_data(report.build(data))

    assert result == [
        {
            "title": "Best clickbait",
            "ctr": 25.0,
            "retention_rate": 22,
        },
        {
            "title": "First video",
            "ctr": 18.2,
            "retention_rate": 35,
        },
    ]
