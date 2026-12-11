import json
import threading
from datetime import datetime, timezone

from database.db import get_db
from integrations.google_sheets import log_task
from shared.agent_runner import load_instructions
from shared.ai_engine import ask_ai


def current_time():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sync_ledger(task):
    log_task(
        task["task_id"],
        task["created_at"],
        task["assigned_by"] or "Boss",
        task["employee"],
        task["title"] or task["description"],
        task["priority"] or "Medium",
        task["status"],
        task["result_link"] or "",
        task["completion_time"] or "",
        task["deadline"] or "",
    )


def execute_boss_task(task_id):
    with get_db() as db:
        task = db.execute(
            "SELECT * FROM tasks WHERE task_id = ?",
            (task_id,),
        ).fetchone()
        if task is None:
            raise ValueError(f"Task not found: {task_id}")
        task = dict(task)

    if task["status"] not in ("Queued", "Pending", "Assigned"):
        return task

    started_at = current_time()
    with get_db() as db:
        db.execute(
            """
            UPDATE tasks
            SET status = 'In Progress', started_at = COALESCE(started_at, ?)
            WHERE task_id = ?
            """,
            (started_at, task_id),
        )
        db.execute(
            """
            INSERT INTO activity_logs (
                project_id, agent_name, task_performed, output_status, timestamp
            ) VALUES (?, ?, ?, 'In Progress', ?)
            """,
            (
                task["project_id"],
                task["employee"],
                task["title"] or task["description"],
                started_at,
            ),
        )

    try:
        instructions = load_instructions(task["employee"])
        prompt = (
            f"Task: {task['title'] or task['description']}\n"
            f"Details: {task['description']}\n"
            "Complete the task and return a concise, actionable result."
        )
        output = ask_ai(prompt, instructions)
        completed_at = current_time()
        status = "Completed"
        failure_message = ""
    except Exception as error:
        output = ""
        completed_at = current_time()
        status = "Blocked"
        failure_message = str(error)

    with get_db() as db:
        db.execute(
            """
            UPDATE tasks
            SET status = ?, output = ?, error = ?, completed_at = ?,
                completion_time = ?
            WHERE task_id = ?
            """,
            (
                status,
                output,
                failure_message,
                completed_at,
                completed_at if status == "Completed" else "",
                task_id,
            ),
        )
        db.execute(
            """
            INSERT INTO activity_logs (
                project_id, agent_name, task_performed, output_status, timestamp
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (
                task["project_id"],
                task["employee"],
                task["title"] or task["description"],
                status,
                completed_at,
            ),
        )
        updated = db.execute(
            "SELECT * FROM tasks WHERE task_id = ?",
            (task_id,),
        ).fetchone()

    updated_task = dict(updated)
    try:
        sync_ledger(updated_task)
    except Exception as ledger_error:
        with get_db() as db:
            db.execute(
                """
                UPDATE tasks
                SET error = ?
                WHERE task_id = ?
                """,
                (
                    f"{failure_message}; Google Sheets sync failed: {ledger_error}"
                    if failure_message
                    else f"Google Sheets sync failed: {ledger_error}",
                    task_id,
                ),
            )
    return updated_task


def start_boss_task(task_id):
    thread = threading.Thread(
        target=execute_boss_task,
        args=(task_id,),
        daemon=True,
        name=f"boss-task-{task_id}",
    )
    thread.start()
    return thread
