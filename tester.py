import subprocess
import sys

class TestAgent:
    def run_tests(self):
        result = subprocess.run([sys.executable, "-m", "pytest", "-q"], capture_output=True, text=True)
        return {"passed": result.returncode == 0, "returncode": result.returncode,
                "stdout": result.stdout[-3000:], "stderr": result.stderr[-1500:]}
