# Cookie Monster (WEASEL) — CTF challenge (Web, Medium)

## Overview
A tiny Flask-based web app intended as a weasel/web challenge. User profile is stored as a Base64-encoded JSON in a cookie named `profile`. The server trusts the cookie for authorization. If a user can change their cookie so that `role` becomes `admin`, the `/admin` page will display the flag.

**Flag (fixed for this packaged challenge):**
`42BCN[WEASEL]{admin_cookie_7f4b}`

## How to run (Docker)
From the project directory:

```bash
# build image
docker build -t weasel_ctf .

# run (exposes port 5000)
docker run --rm -p 5000:5000 weasel_ctf



