# Token Time Travel - Admin Documentation

## ⚠️ ORGANIZERS ONLY - DO NOT SHARE WITH PLAYERS

This directory contains solutions, hints, and administrative materials for the Token Time Travel CTF challenge.

## Directory Contents

### Solution Materials
- **`writeup.md`** - Complete step-by-step solution walkthrough
- **`solve.py`** - Automated solution script
- **`hints.md`** - Progressive 6-level hint system
- **`QUICKREF.sh`** - Quick reference card for testing

### Documentation
- **`challenge_spec.md`** - Comprehensive technical specification (15KB)
- **`SUMMARY.md`** - Challenge overview and analysis
- **`COMPARISON.md`** - Comparison with other challenges

## Quick Validation

### Test the Challenge is Working

```bash
# From the token_time_travel directory
cd ..
./test.sh
```

Expected output: All tests should pass ✓

### Manual Solution Test

```bash
cd admin
python3 solve.py
```

Expected output: Flag should be retrieved successfully

## Flag Information

**Flag:** `42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}`  
**Format:** `42BCN{...}`  
**Case-sensitive:** Yes

## Vulnerability Details

**Type:** JWT "none" algorithm acceptance (CVE-2015-9235)  
**CWE:** CWE-347 (Improper Verification of Cryptographic Signature)

The server accepts tokens with `"alg": "none"` in the header, which bypasses signature verification entirely.

## Solution Overview

1. Login to get user token
2. Decode JWT using jwt.io or Python
3. Modify header: `"alg": "HS256"` → `"alg": "none"`
4. Modify payload: `"role": "user"` → `"role": "admin"`
5. Modify payload: `"username": "X"` → `"username": "admin"`
6. Re-encode header and payload (base64url)
7. Create new token: `{header}.{payload}.` (note trailing dot)
8. Submit to `/api/admin` with Authorization header
9. Receive flag

## Testing Checklist

Before deploying to players:

- [ ] Container builds successfully
- [ ] Web interface loads correctly
- [ ] Login endpoint works
- [ ] User token denies admin access
- [ ] Forged token grants admin access
- [ ] Flag is correct
- [ ] No hints visible in UI
- [ ] No solution files accessible
- [ ] Logs working properly
- [ ] Health check passes

## Deployment Configuration

### Environment Variables
```bash
FLASK_ENV=production
PYTHONUNBUFFERED=1
PORT=8088
```

### Resource Limits
```yaml
CPU: 0.5 cores
Memory: 256MB
Disk: 100MB
```

### Network
- No internet access required
- Isolated container network
- Port 8088 exposed

## Monitoring

### Health Check
```bash
curl -f http://[SERVER_IP]:8088/ || echo "DOWN"
```

### Log Monitoring
```bash
docker logs -f token_time_travel
```

Look for:
- `[STARTUP]` - Server started
- `[SOLVE]` - Player got flag

## Common Player Issues

### "Token expired"
**Answer:** This is expected. They need to modify the expiration claim or use the "none" algorithm to bypass it.

### "Access denied"
**Answer:** They need BOTH `"role": "admin"` AND `"username": "admin"` in the payload.

### "Invalid token"
**Answer:** Common issues:
- Missing trailing dot
- Wrong base64 encoding (use base64url, not standard base64)
- Extra spaces in JSON
- Wrong separator between parts

## Hint Release Schedule (Optional)

If using progressive hints on the platform:

**After 30 minutes:** Release Hint 1 (JWT structure)  
**After 60 minutes:** Release Hint 2 (role claim)  
**After 90 minutes:** Release Hint 3 (algorithm weakness)

## Expected Statistics

**Solve rate:** 40-60% of intermediate teams  
**Average time:** 25-35 minutes  
**First blood:** ~15 minutes (expert teams)

## Red Flags

If players are solving too quickly (<5 minutes), check:
- Hints accidentally enabled
- Solution files accessible
- Flag leaked in documentation
- Challenge too easy (wrong version deployed)

## Emergency Procedures

### Challenge Down
```bash
docker-compose restart
# or
docker restart token_time_travel
```

### Flag Compromise
If flag is leaked:
1. Stop the challenge immediately
2. Change flag in `app.py`
3. Rebuild container
4. Redeploy
5. Invalidate previous submissions

### Container Issues
```bash
# View logs
docker logs token_time_travel

# Shell access (debugging only)
docker exec -it token_time_travel /bin/bash

# Rebuild from scratch
docker-compose down -v
docker-compose up --build -d
```

## Post-CTF

After the CTF ends, you can:
1. Share `writeup.md` with all participants
2. Publish `challenge_spec.md` for educational use
3. Release `solve.py` as a reference solution
4. Use in training workshops

## Credits

**Author:** ALI Team  
**Inspiration:** CVE-2015-9235 (Real JWT vulnerability)  
**Based on:** Vulnerabilities found in PayPal, Auth0, Zendesk  

## Security Note

This challenge contains **intentional vulnerabilities**. Never use these patterns in production code. Always:
- Reject "none" algorithm explicitly
- Use algorithm whitelisting
- Verify signatures with strong secrets
- Validate all token claims
- Implement defense in depth

---

**Last Updated:** 2025-10-22  
**Version:** 1.0  
**Status:** Production Ready
