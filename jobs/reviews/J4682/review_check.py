"""Production review entry: copy the ledgers, record hash and time, run every test, allow no skip.

Reads the two ledgers given and writes only to a new temporary directory.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from readers import digest

REPO = Path(__file__).resolve().parents[3]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--account', type=Path, required=True)
    parser.add_argument('--spend', type=Path, required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='ledger-review-') as tmp:
        data = args.account.read_bytes(), args.spend.read_bytes()
        files = [Path(tmp) / n for n in ('a.jsonl', 's.jsonl', 'manifest.json')]
        manifest = dict(account_sha256=digest(data[0]), spend_sha256=digest(data[1]),
                        captured_at=datetime.now(timezone.utc).isoformat())
        files[0].write_bytes(data[0])
        files[1].write_bytes(data[1])
        files[2].write_text(json.dumps(manifest))
        env = dict(os.environ, J4682_REQUIRE_REAL='1', PYTHONDONTWRITEBYTECODE='1', **dict(zip(
            ('J4682_ACCOUNT_SNAPSHOT', 'J4682_SPEND_SNAPSHOT', 'J4682_SNAPSHOT_MANIFEST'), map(str, files))))
        run = subprocess.run([sys.executable, '-m', 'unittest', 'tests.test_j4682_flow_compatibility'],
                             cwd=REPO, env=env, capture_output=True, text=True)
        unchanged = (digest(args.account.read_bytes()), digest(args.spend.read_bytes())) == (
            manifest['account_sha256'], manifest['spend_sha256'])
    print(run.stderr[-3000:])
    ok = run.returncode == 0 and 'skipped' not in run.stderr and unchanged
    print(json.dumps(dict(manifest, ok=ok, live_sources_unchanged=unchanged), indent=1))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
