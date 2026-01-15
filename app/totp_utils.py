import base64
import pyotp
import time


def hex_to_base32(hex_seed: str) -> str:
    """
    Convert 64-character hex seed to base32 string
    (Required by all TOTP libraries)
    """

    # Step 1: hex → bytes
    seed_bytes = bytes.fromhex(hex_seed)

    # Step 2: bytes → base32
    base32_seed = base64.b32encode(seed_bytes).decode("utf-8")

    return base32_seed


def generate_totp_code(hex_seed: str):
    """
    Generate current TOTP code and remaining validity time
    """

    base32_seed = hex_to_base32(hex_seed)

    # Step 3: Create TOTP object (defaults = SHA1, 30s, 6 digits)
    totp = pyotp.TOTP(base32_seed)

    # Step 4: Generate code
    code = totp.now()

    # Step 5: Calculate remaining seconds in this 30s window
    valid_for = 30 - (int(time.time()) % 30)

    return code, valid_for


def verify_totp_code(hex_seed: str, code: str) -> bool:
    """
    Verify TOTP code with ±1 time window tolerance (±30s)
    """

    base32_seed = hex_to_base32(hex_seed)
    totp = pyotp.TOTP(base32_seed)

    # valid_window=1 → accept previous, current, next period
    return totp.verify(code, valid_window=1)
