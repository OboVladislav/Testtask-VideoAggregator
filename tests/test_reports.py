import pytest

from src.exceptions.exeptions import UnknownReportError
from src.model import Video
from src.reports.clickbait_report import ClickBaitReport
from src.reports.reports import get_report


def test_clickbait_report_filters_and_sorts_videos() -> None:
    videos = [
        Video("High ctr bad retention", 18.2, 35, 100, 10, 4.2),
        Video("Best clickbait", 25.0, 22, 200, 20, 2.5),
        Video("Good retention", 21.0, 55, 300, 30, 7.0),
        Video("Low ctr", 8.5, 30, 400, 40, 6.5),
    ]

    result = ClickBaitReport().build(videos)

    assert [video.title for video in result] == [
        "Best clickbait",
        "High ctr bad retention",
    ]


def test_get_report_returns_registered_report() -> None:
    assert isinstance(get_report("ClickBait"), ClickBaitReport)


def test_get_report_raises_for_unknown_report() -> None:
    with pytest.raises(UnknownReportError) as error:
        get_report("Unknown")

    assert "Available reports: ClickBait" in str(error.value)
