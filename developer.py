from pathlib import Path

class DeveloperAgent:
    TARGET = Path("nightwatch/sample_utils.py")

    def implement(self, task):
        if task["id"] != "TASK-001":
            return {"changed": False, "message": "No implementation registered."}
        source = "import re\n\n" + \
            "def slugify(value: str) -> str:\n" + \
            '    """Convert text to a lowercase, hyphen-separated slug."""\n' + \
            '    normalized = re.sub(r"\\s+", "-", value.strip())\n' + \
            '    return re.sub(r"[^a-zA-Z0-9-]", "", normalized).lower()\n'
        self.TARGET.write_text(source, encoding="utf-8")
        return {"changed": True, "message": "Implemented whitespace normalization."}
