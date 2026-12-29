import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as temp:
    out = Path(temp) / "report"
    cmd = [sys.executable, str(root / "src/export.py"), "--out", str(out)]

    def call(extra):
        return subprocess.run(
            cmd + extra, capture_output=True, env={}, timeout=10
        ).returncode

    live = ["--item", "MLM1:4"]
    for bad in [live, ["--authorized"], live + ["--authorized"]]:
        if call(bad) != 2 or out.exists():
            raise SystemExit("Unexpected access or output")
    if call([]) != 0:
        raise SystemExit("Demo failed")
    for name in ("report.csv", "report.json", "run.json"):
        if (root / "examples" / name).read_bytes() != (out / name).read_bytes():
            raise SystemExit(name)
    if call([]) != 2:
        raise SystemExit("Overwrite not prevented")
    print(
        "PASS: no credentials, authorization gate, demo, output parity and no overwrite"
    )
