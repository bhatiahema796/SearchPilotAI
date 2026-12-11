import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database.db as db_module
from database.db import get_db, initialize_database
from shared.boss_task_runner import execute_boss_task
from shared.project_service import create_project


class BossTaskRunnerTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        db_module.DB_PATH = Path(self.temp_dir.name) / "test.db"
        initialize_database()
        project = create_project(
            company_name="Test Company",
            website_url="https://example.com",
        )
        self.task_id = project["tasks"][0]["task_id"]
        with get_db() as db:
            db.execute(
                """
                UPDATE tasks
                SET title = 'Test task', status = 'Queued',
                    assigned_by = 'Boss', priority = 'High'
                WHERE task_id = ?
                """,
                (self.task_id,),
            )

    def tearDown(self):
        self.temp_dir.cleanup()

    @patch("shared.boss_task_runner.sync_ledger")
    @patch("shared.boss_task_runner.ask_ai", return_value="Completed output")
    @patch("shared.boss_task_runner.load_instructions", return_value="Test instructions")
    def test_successful_task_updates_database_and_ledger(
        self,
        _load_instructions,
        _ask_ai,
        sync_ledger,
    ):
        result = execute_boss_task(self.task_id)

        self.assertEqual(result["status"], "Completed")
        self.assertEqual(result["output"], "Completed output")
        self.assertTrue(result["completion_time"])
        sync_ledger.assert_called_once()

    @patch("shared.boss_task_runner.sync_ledger")
    @patch("shared.boss_task_runner.ask_ai", side_effect=RuntimeError("AI unavailable"))
    @patch("shared.boss_task_runner.load_instructions", return_value="Test instructions")
    def test_failed_task_is_blocked_and_synchronized(
        self,
        _load_instructions,
        _ask_ai,
        sync_ledger,
    ):
        result = execute_boss_task(self.task_id)

        self.assertEqual(result["status"], "Blocked")
        self.assertIn("AI unavailable", result["error"])
        sync_ledger.assert_called_once()


if __name__ == "__main__":
    unittest.main()
