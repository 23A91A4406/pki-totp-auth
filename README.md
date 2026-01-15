# PKI + TOTP Authentication Microservice

This project implements a secure, containerized authentication microservice demonstrating **enterprise-grade security practices** using **Public Key Infrastructure (PKI)** and **Time-based One-Time Password (TOTP)** two-factor authentication.

The system combines asymmetric cryptography, REST APIs, Docker containerization, persistent storage, and cron-based automation to create a production-ready authentication service.

---

## Objective

- Secure seed transmission using RSA 4096-bit encryption
- Two-factor authentication using TOTP (RFC 6238)
- Containerized deployment with Docker
- Persistent data storage across container restarts
- Automated cron job execution in UTC
- Cryptographic proof of work using RSA-PSS

---

## Cryptography Details

- **Key Type:** RSA
- **Key Size:** 4096 bits
- **Public Exponent:** 65537
- **Seed Decryption:** RSA-OAEP with SHA-256 and MGF1
- **Commit Signing:** RSA-PSS with SHA-256 and maximum salt length
- **Signature Encryption:** RSA-OAEP with SHA-256
- **Seed Format:** 64-character hexadecimal string

---

## TOTP Configuration

- **Algorithm:** SHA-1
- **Time Period:** 30 seconds
- **Digits:** 6
- **Seed Conversion:** Hex → Base32
- **Verification Window:** ±1 period (±30 seconds)

---

## REST API Endpoints

### POST /decrypt-seed
Decrypts the encrypted seed using the student private key and stores it persistently.

**Request**
{
  "encrypted_seed": "<base64_string>"
}
Response

{ "status": "ok" }

### GET /generate-2fa
Generates the current TOTP code using the stored seed.

Response

{
  "code": "123456",
  "valid_for": 30
}

### POST /verify-2fa
Verifies a submitted TOTP code with time window tolerance.

Request
{
  "code": "123456"
}
Response
{
  "valid": true
}

---
## Docker & Persistence

The application runs inside a Docker container

Persistent volumes are used for secure data storage:

/data → decrypted seed storage

/cron → cron job output logs

Timezone is enforced as UTC

API is exposed on port 8080

---
## Cron Job

Executes every minute

Reads the decrypted seed from /data/seed.txt

Generates the current TOTP code

Logs output to /cron/last_code.txt in UTC format

Log Format

YYYY-MM-DD HH:MM:SS - 2FA Code: XXXXXX