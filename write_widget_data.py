"""Writes <journal dir>/widget-data.json for the iPhone home-screen widget (read from the journal-data branch through raw.githubusercontent.com).
Called by the workflow after the journal is saved. Information only: it never touches a trade. Usage: python write_widget_data.py /tmp/jdata/journal"""
import json
import os
import sys

import cumulative


def main(journal_dir):
    data = cumulative.widget_payload(journal_dir)
    with open(os.path.join(journal_dir, "widget-data.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    print(f"[widget] wrote widget-data.json ({data['date']}): today A {data['today']['a']} B {data['today']['b']}, WTD B {data['wtd']['b']}, MTD B {data['mtd']['b']}, YTD B {data['ytd']['b']}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "journal")
