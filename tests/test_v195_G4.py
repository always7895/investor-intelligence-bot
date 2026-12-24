"""Area G4: alarms to the owner. The messages themselves are tested in cloud/test/gap-G4.test.ts."""
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

import source_health as health
import v345_collect as collect

ROOT = Path(__file__).resolve().parents[1]


def test_the_worker_understands_the_health_rows():
    """The Worker knows the hourly pool by its name and tells a review from an outage by the words of the reason."""
    worker = (ROOT / "cloud/src/v213/card-extras.ts").read_text("utf-8")
    assert re.findall(r'hourly = source === "([^"]+)"', worker) == [c.source for c in health.CHECKS if "pool" in c.logs]
    ends = re.compile(re.search(r"const ends = .*?/(.+?)/", worker)[1])
    days = sorted({row.get("review_valid_through") or row.get("review_by") for name in collect.EXPIRY_FILES
                   for doc in [json.loads((ROOT / "config" / name).read_text("utf-8"))] for row in doc.get("providers") or doc.get("entries") or []} - {None, ""})
    for shift, word in ((-20, "soon"), (1, "fail")):
        found = health.expiries(ROOT, datetime.fromisoformat(days[-1]).date() + timedelta(shift))
        assert word in {status for status, _ in found.values()}
        assert all(ends.search(reason) for _, reason in found.values())
    assert ends.search(health._why("FAILED", "RIGHTS_EXPIRED"))
    assert not any(ends.search(health._why("FAILED", code)) for code in ("HTTP 403", "124", "URLError", "ValueError"))
