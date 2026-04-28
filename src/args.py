import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="CLI application for YouTube video reports",
        allow_abbrev=False,
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files",
    )

    parser.add_argument(
        "--report",
        required=True,
        help="Report name",
    )

    return parser.parse_args()
