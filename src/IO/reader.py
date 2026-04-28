import csv
from pathlib import Path

from src.exceptions.exeptions import UnknownFileExtension
from src.model import Video


def validate_csv_file(file_path: Path) -> None:
    if file_path.suffix.lower() != ".csv":
        raise UnknownFileExtension(f"Expected CSV file: {file_path}")


def read_data(files: list[Path]) -> list[Video]:
    data = []
    for file in files:
        file_path = Path(file)
        validate_csv_file(file_path)

        with file_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)

            # тест не нужен на проверку полного наличия всех полей в файле тк
            # считаем, что содержимое файлов всегда валидно
            for row in reader:
                data.append(Video(
                    title=row['title'],
                    ctr=float(row['ctr']),
                    retention_rate=int(row['retention_rate']),
                    views=int(row['views']),
                    likes=int(row['likes']),
                    avg_watch_time=float(row['avg_watch_time'])
                ))

    return data
