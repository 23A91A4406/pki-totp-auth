import sys
from datetime import datetime, timezone

# FORCE python to see /app as module root
sys.path.insert(0, "/app")

from app.totp_utils import generate_totp_code

SEED_FILE_PATH = "/data/seed.txt"

try:
    with open(SEED_FILE_PATH, "r") as f:
        seed = f.read().strip()

    code, _ = generate_totp_code(seed)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    print(f"{ts} - 2FA Code: {code}")

except Exception as e:
    print(f"ERROR: {e}")
