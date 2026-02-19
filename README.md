# pushtotp

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A minimal HTTP service that serves the current TOTP code on demand.

Useful for scripts, local tooling, or browser access when you want the current OTP without reaching for your phone.

## Security note

The service exposes only the rotating OTP — no account names, issuers, or secrets are leaked. The code is valid for at most 30 seconds and contains no useful information on its own. That said, anyone who can reach the port can fetch the current code, so bind accordingly or firewall the port if needed.

## Installation

```sh
# With uv (recommended)
git clone https://github.com/n0tlu5/pushtotp
cd pushtotp
uv sync

# With pip
pip install .
```

## Usage

```sh
# uv
TOTP_SECRET=<your_base32_secret> uv run uvicorn app:app --host 0.0.0.0 --port 8000

# plain Python
TOTP_SECRET=<your_base32_secret> uvicorn app:app --host 0.0.0.0 --port 8000
```

### Configuration

| Variable | Required | Default | Description |
|---|---|---|---|
| `TOTP_SECRET` | yes | — | Base32-encoded TOTP secret (from your authenticator app's setup QR) |
| `PORT` | no | `8000` | Port to listen on (only used when running via `python app.py`) |

## API

### `GET /totp`

Returns the current TOTP code and how many seconds it remains valid.

```sh
curl http://localhost:8000/totp
```

```json
{
  "otp": "123456",
  "valid_for_seconds": 17
}
```

`GET /` is an alias for the same response.

Interactive docs are available at `http://localhost:8000/docs`.

## Docker

```sh
docker build -t pushtotp .
docker run -e TOTP_SECRET=<your_base32_secret> -p 8000:8000 pushtotp
```

## License

[MIT](LICENSE)
