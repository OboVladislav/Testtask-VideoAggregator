from tabulate import tabulate

from src.model import Video


def prepare_data(
    data: list[Video],
    params: list[str] | None = None,
) -> list[dict]:
    if params is None:
        params = ["title", "ctr", "retention_rate"]

    prepared_data: list[dict] = [
        {
            param: getattr(video, param)
            for param in params
        }
        for video in data
    ]
    return prepared_data


def print_data(data: list[dict]) -> None:
    print(tabulate(data, headers="keys", tablefmt="grid"))
