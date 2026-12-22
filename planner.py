import json
from pathlib import Path

class PlannerAgent:
    def __init__(self, task_file="tasks.json"):
        self.task_file = Path(task_file)

    def next_task(self):
        tasks = json.loads(self.task_file.read_text(encoding="utf-8"))
        return next((task for task in tasks if task.get("status") != "done"), None)

    def mark_done(self, task_id):
        tasks = json.loads(self.task_file.read_text(encoding="utf-8"))
        for task in tasks:
            if task["id"] == task_id:
                task["status"] = "done"
        self.task_file.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")
