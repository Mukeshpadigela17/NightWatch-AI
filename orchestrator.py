import json
import time
from datetime import datetime, timezone
from pathlib import Path
from .agents.planner import PlannerAgent
from .agents.developer import DeveloperAgent
from .agents.tester import TestAgent
from .agents.quality import QualityAgent
from .integrations import integration_status

class Orchestrator:
    def __init__(self):
        self.planner, self.developer = PlannerAgent(), DeveloperAgent()
        self.tester, self.quality = TestAgent(), QualityAgent()
        Path("runs").mkdir(exist_ok=True)
        Path(".nightwatch").mkdir(exist_ok=True)
        self.state_file = Path(".nightwatch/state.json")
        self.log_file = Path("runs/nightwatch.jsonl")

    def log(self, event, **data):
        record = {"timestamp": datetime.now(timezone.utc).isoformat(), "event": event, **data}
        with self.log_file.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
        print(json.dumps(record))

    def checkpoint(self, task_id, stage):
        self.state_file.write_text(json.dumps({"updated_at": datetime.now(timezone.utc).isoformat(),
            "task_id": task_id, "stage": stage}, indent=2), encoding="utf-8")

    def cycle(self):
        task = self.planner.next_task()
        if not task:
            self.log("idle", message="No pending tasks; waiting for new work.")
            return
        self.log("task_selected", task_id=task["id"], title=task["title"])
        self.checkpoint(task["id"], "planned")
        change = self.developer.implement(task)
        self.log("developer_result", task_id=task["id"], result=change)
        self.checkpoint(task["id"], "implemented")
        tests = self.tester.run_tests()
        self.log("test_result", task_id=task["id"], result=tests)
        if not tests["passed"]:
            self.checkpoint(task["id"], "test_failed")
            return
        quality = self.quality.inspect()
        self.log("quality_result", task_id=task["id"], result=quality)
        if not quality["passed_command"]:
            self.checkpoint(task["id"], "quality_failed")
            return
        self.planner.mark_done(task["id"])
        self.checkpoint(task["id"], "done")
        self.log("task_completed", task_id=task["id"])

    def run(self, cycles=None, hours=None):
        started, count = time.monotonic(), 0
        self.log("run_started", requested_cycles=cycles, requested_hours=hours,
                 integrations=integration_status())
        try:
            while (cycles is None or count < cycles) and (hours is None or time.monotonic()-started < hours*3600):
                self.cycle()
                count += 1
                if cycles is None and hours is None:
                    break
                time.sleep(30)
        except KeyboardInterrupt:
            self.log("run_interrupted", checkpoint_retained=True)
        finally:
            self.log("run_stopped", cycles=count)
            Path("runs/latest-report.md").write_text(
                "# NightWatch AI Run Report\\n\\n"
                f"- Generated: {datetime.now(timezone.utc).isoformat()}\\n"
                f"- Cycles: {count}\\n"
                "- See `nightwatch.jsonl` for timestamped events.\\n", encoding="utf-8")
