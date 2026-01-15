import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from cryptography.hazmat.primitives import serialization

from app.crypto_utils import decrypt_seed
from app.totp_utils import generate_totp_code, verify_totp_code

app = FastAPI()

SEED_FILE_PATH = "/data/seed.txt"


# -------------------- Request Models --------------------

class DecryptSeedRequest(BaseModel):
    encrypted_seed: str


class Verify2FARequest(BaseModel):
    code: str


# -------------------- Helper Functions --------------------

def load_student_private_key():
    try:
        with open("student_private.pem", "rb") as key_file:
            return serialization.load_pem_private_key(
                key_file.read(),
                password=None
            )
    except Exception:
        raise HTTPException(status_code=500, detail="Private key load failed")


def read_seed_from_storage():
    if not os.path.exists(SEED_FILE_PATH):
        raise HTTPException(status_code=500, detail="Seed not decrypted yet")
    return open(SEED_FILE_PATH).read().strip()


# -------------------- API Endpoints --------------------

@app.post("/decrypt-seed")
def decrypt_seed_endpoint(request: DecryptSeedRequest):
    try:
        private_key = load_student_private_key()
        seed = decrypt_seed(request.encrypted_seed, private_key)

        os.makedirs("/data", exist_ok=True)
        with open(SEED_FILE_PATH, "w") as f:
            f.write(seed)

        return {"status": "ok"}

    except Exception:
        raise HTTPException(status_code=500, detail="Decryption failed")


@app.get("/generate-2fa")
def generate_2fa():
    seed = read_seed_from_storage()
    code, valid_for = generate_totp_code(seed)
    return {
        "code": code,
        "valid_for": valid_for
    }


@app.post("/verify-2fa")
def verify_2fa(request: Verify2FARequest):
    if not request.code:
        raise HTTPException(status_code=400, detail="Missing code")

    seed = read_seed_from_storage()
    is_valid = verify_totp_code(seed, request.code)

    return {"valid": is_valid}
