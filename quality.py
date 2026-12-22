import os
import shutil
import subprocess

class QualityAgent:
    def inspect(self):
        scanner = shutil.which("sonar-scanner")
        if scanner and os.getenv("SONAR_TOKEN"):
            result = subprocess.run([scanner], capture_output=True, text=True, env=os.environ.copy())
            return {"mode": "sonarqube", "passed_command": result.returncode == 0,
                    "returncode": result.returncode, "stdout": result.stdout[-3000:],
                    "stderr": result.stderr[-1500:],
                    "note": "Verify the quality gate separately in SonarQube Cloud."}
        source = open("nightwatch/sample_utils.py", encoding="utf-8").read()
        checks = {"function_present": "def slugify" in source,
                  "docstring_present": "Convert text" in source,
                  "no_tabs": "\\t" not in source}
        return {"mode": "local-fallback", "checks": checks, "passed_command": all(checks.values()),
                "note": "SonarQube was NOT run; local fallback only."}
