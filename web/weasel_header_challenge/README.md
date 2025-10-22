# Hidden Request (WEASEL) — Web (Medium)

An HTTP endpoint returns the flag only when a specific header is sent.

**Flag:** `42BCN[WEASEL]{header_found_2a}`

## Run (Docker)
```bash
docker build -t weasel_header_ctf .
docker run --rm -p 5001:5001 weasel_header_ctf
# open http://localhost:5001
