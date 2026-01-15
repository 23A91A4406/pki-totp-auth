import base64
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding


def decrypt_seed(encrypted_seed_b64: str, private_key) -> str:
    """
    Decrypt base64-encoded encrypted seed using RSA/OAEP with SHA-256

    Args:
        encrypted_seed_b64: Base64-encoded ciphertext
        private_key: Loaded RSA private key object

    Returns:
        Decrypted 64-character hex seed string
    """

    # Step 1: Base64 decode
    ciphertext = base64.b64decode(encrypted_seed_b64)

    # Step 2: RSA OAEP decryption (STRICT parameters)
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # Step 3: Convert bytes → string
    seed = plaintext.decode("utf-8").strip()

    # Step 4: Validate seed format (VERY IMPORTANT)
    if len(seed) != 64:
        raise ValueError("Seed must be exactly 64 hex characters")

    if not all(c in "0123456789abcdef" for c in seed):
        raise ValueError("Seed contains invalid hex characters")

    return seed
