import base64
import binascii
import os
import time

import pyotp
import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse

secret = os.environ.get("TOTP_SECRET")
if not secret:
    raise RuntimeError("TOTP_SECRET environment variable is not set")

# Normalize: strip whitespace and uppercase (tolerates copy-paste artifacts)
secret = secret.strip().upper()

# Validate base32 encoding
try:
    decoded = base64.b32decode(secret, casefold=True)
except binascii.Error as exc:
    raise RuntimeError(f"TOTP_SECRET is not valid base32: {exc}") from exc

# Enforce minimum key length (RFC 4226: >= 128 bits; 80 bits is the hard floor)
if len(decoded) < 10:
    raise RuntimeError(
        f"TOTP_SECRET is too short ({len(decoded)} bytes). "
        "Provide at least 16 base32 characters (80 bits)."
    )

totp = pyotp.TOTP(secret)
app = FastAPI(
    title="pushtotp",
    description="Expose a TOTP code over HTTP.",
    version="0.1.0",
)


def totp_response() -> dict:
    valid_for_seconds = 30 - (int(time.time()) % 30)
    return {"otp": totp.now(), "valid_for_seconds": valid_for_seconds}


@app.get("/")
def root():
    return JSONResponse(totp_response())


@app.get("/totp")
def get_totp():
    return JSONResponse(totp_response())


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
