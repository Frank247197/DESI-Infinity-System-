
"""Dataset export utilities."""

import csv
import json
from pathlib import Path


class DataExporter:
    @staticmethod
    def export_json(records, destination):
        path = Path(destination)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as stream:
            json.dump(
                list(records),
                stream,
                ensure_ascii=False,
                indent=2,
                allow_nan=False,
            )

        return path

    @staticmethod
    def export_csv(records, destination, fields=None):
        records = list(records)

        if fields is None:
            fields = sorted({
                key
                for record in records
                for key in record.get("values", record).keys()
            })

        path = Path(destination)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=fields,
                extrasaction="ignore",
            )
            writer.writeheader()

            for record in records:
                writer.writerow(record.get("values", record))

        return path
