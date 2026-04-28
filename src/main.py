import sys

from src.args import parse_args
from src.exceptions.exeptions import AppError, EmptyDataError
from src.IO.reader import read_data
from src.reports.reports import get_report

from src.IO.writer import print_data, prepare_data


def main() -> None:
    args = parse_args()

    try:
        data = read_data(args.files)
        if not data:
            raise EmptyDataError("No data found")

        report = get_report(args.report)
        reported_data = report.build(data)
        print_data(prepare_data(reported_data))

    except FileNotFoundError as e:
        print(f"File not found: {e.filename}", file=sys.stderr)

    except PermissionError as e:
        print(f"Permission denied: {e.filename}", file=sys.stderr)

    except IsADirectoryError as e:
        print(f"Expected file, got directory: {e.filename}", file=sys.stderr)

    except UnicodeDecodeError as e:
        print(f"File encoding error: {e}", file=sys.stderr)

    except AppError as e:
        print(f"Error: {e}", file=sys.stderr)

    except OSError as e:
        print(f"File error: {e}", file=sys.stderr)


if __name__ == '__main__':
    main()
