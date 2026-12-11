import unittest
from datetime import datetime, timezone
from unittest.mock import patch

from integrations.email_report import generate_ledger_daily_report


class EmailReportTests(unittest.TestCase):

    @patch("integrations.email_report.read_task_ledger")
    def test_report_uses_live_ledger_counts(self, read_task_ledger):
        today = datetime.now(timezone.utc).isoformat(timespec="seconds")
        read_task_ledger.return_value = [
            {
                "Task ID": "TASK-1",
                "Timestamp": today,
                "Assigned By": "Boss",
                "Agent Name": "keyword-researcher",
                "Task Description": "Research keywords",
                "Priority": "High",
                "Status": "Completed",
                "Output / Result Link": "",
                "Completion Time": today,
                "Deadline": "2026-12-12",
            },
            {
                "Task ID": "TASK-2",
                "Timestamp": today,
                "Assigned By": "Boss",
                "Agent Name": "seo-content-writer",
                "Task Description": "Write a brief",
                "Priority": "Medium",
                "Status": "Blocked",
                "Output / Result Link": "",
                "Completion Time": "",
                "Deadline": "2026-12-12",
            },
        ]

        report = generate_ledger_daily_report()

        self.assertIn("Total ledger tasks: 2", report)
        self.assertIn("Completed: 1", report)
        self.assertIn("Blocked: 1", report)
        self.assertIn("keyword-researcher: 1 completed", report)


if __name__ == "__main__":
    unittest.main()
