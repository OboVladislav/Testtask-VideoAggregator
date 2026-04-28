from src.model import Video
from src.reports.base_report import BaseReport


class ClickBaitReport(BaseReport):
    title = "ClickBait"
    description = ("Type of reports which contain clickbait data"
                   "the data is considered clickbait if: "
                   "    1. ctr > 15"
                   "    2.retention_rate < 40")

    def build(self, metrics: list[Video]) -> list[Video]:

        clickbate_list = []
        for metric in metrics:
            if metric.ctr > 15.0 and metric.retention_rate < 40:
                clickbate_list.append(metric)

        sorted_clickbate_list = sorted(
            clickbate_list,
            key=lambda metric: metric.ctr,
            reverse=True,
        )

        return sorted_clickbate_list
