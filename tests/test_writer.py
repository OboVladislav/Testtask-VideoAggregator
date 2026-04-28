from src.IO.writer import prepare_data
from src.model import Video


def test_prepare_data_uses_default_columns() -> None:
    video = Video("First video", 18.2, 35, 45200, 1240, 4.2)

    assert prepare_data([video]) == [
        {
            "title": "First video",
            "ctr": 18.2,
            "retention_rate": 35,
        }
    ]


def test_prepare_data_uses_custom_columns() -> None:
    video = Video("First video", 18.2, 35, 45200, 1240, 4.2)

    assert prepare_data([video], ["title", "views"]) == [
        {
            "title": "First video",
            "views": 45200,
        }
    ]
