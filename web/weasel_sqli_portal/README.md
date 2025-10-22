# SQLi Portal (WEASEL)

- Module: WEASEL (Web)
- Difficulty: Medium → High (depends on sanitization)
- Flag: `42BCN[WEASEL]{sql_bypass_f9}`

## Run (Docker)
```bash
docker build -t weasel_sqli_portal .
docker run --rm -p 5002:5002 weasel_sqli_portal
# http://localhost:5002/login
