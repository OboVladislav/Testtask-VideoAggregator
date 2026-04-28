from typing import Any

from src.exceptions.exeptions import UnknownReportError
from src.reports.clickbait_report import ClickBaitReport

REPORTS = {
    ClickBaitReport.title: ClickBaitReport(),
}


def get_report(report_title: str) -> Any:
    normalized_report_title = report_title.lower()
    for title, report in REPORTS.items():
        if title.lower() == normalized_report_title:
            return report

    available_reports = ", ".join(REPORTS)
    raise UnknownReportError(
        f"Unknown report: {report_title}. "
        f"Available reports: {available_reports}"
    )
