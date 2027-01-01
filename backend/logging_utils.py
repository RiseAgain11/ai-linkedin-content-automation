import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict


LOG_DIR = Path("data/audit_logs")
LOG_FILE = LOG_DIR / "linkedin_runs.jsonl"


def write_audit_log(record: Dict[str, Any]) -> None:
    """
    Append one workflow-run record to the audit log.
    """

    LOG_DIR.mkdir(parents=True, exist_ok=True)

    audit_record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        **record,
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(audit_record, ensure_ascii=False) + "\n")
