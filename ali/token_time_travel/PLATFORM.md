# Token Time Travel - CTF Platform Description

## Challenge Metadata

```yaml
name: "Token Time Travel"
category: "Web Security"
difficulty: "Intermediate"
points: 300
author: "ALI Team"
tags:
  - jwt
  - authentication
  - cryptography
  - web
  - tokens
flag: "42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}"
```

## Description (For CTF Platform)

```
You've intercepted a secure authentication system that uses JWT tokens for session management. Intelligence suggests there's an admin panel at /api/admin, but you only have user-level credentials.

Your mission: Gain administrative access and retrieve the classified flag.

The system appears to use industry-standard JWT authentication. Can you find a way to elevate your privileges?
```

## Deployment Information

**Container:** `token_time_travel:latest`  
**Port:** `8088`  
**Memory:** 256MB  
**CPU:** 0.5 cores  
**Network:** Isolated (no internet access needed)

## Connection Info

```
URL: http://[SERVER_IP]:8088
```

## Hints (Optional - Release Progressively)

These hints should be released only if players are stuck for extended periods:

**Hint 1 (100 points deduction):**
```
JWT tokens consist of three parts: header, payload, and signature. Tools like jwt.io can help you understand their structure.
```

**Hint 2 (150 points deduction):**
```
The server accepts multiple signing algorithms. Some algorithms are more secure than others...
```

**Hint 3 (200 points deduction):**
```
Research JWT "none" algorithm vulnerabilities. This was a real CVE (CVE-2015-9235) that affected major companies.
```

## Scoring

- **Full points:** 300 (no hints)
- **Hint 1:** 200 points
- **Hint 2:** 150 points  
- **Hint 3:** 100 points
- **First blood bonus:** +50 points

## Solution Verification

Flag format: `42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}`

Players should submit exactly this flag (case-sensitive).

## Expected Solve Rate

- **Beginner teams:** 10-20% (with hints)
- **Intermediate teams:** 60-70%
- **Advanced teams:** 90-95%

## Average Solve Time

- **Without hints:** 25-35 minutes
- **With hints:** 15-20 minutes
- **Expert solvers:** 10-15 minutes

## Learning Outcomes

Players who complete this challenge will learn:
- JWT token structure and encoding
- Algorithm confusion attacks
- The danger of accepting "none" algorithm
- Base64URL encoding specifics
- Proper JWT implementation practices

## Health Monitoring

**Health Check Endpoint:** `http://[SERVER_IP]:8088/`  
**Expected Response:** HTTP 200 with HTML content

**Monitoring Command:**
```bash
curl -f http://[SERVER_IP]:8088/ || alert "Token Time Travel is down"
```

## Resource Requirements

```yaml
resources:
  requests:
    memory: "128Mi"
    cpu: "250m"
  limits:
    memory: "256Mi"
    cpu: "500m"
```

## Security Isolation

- Container runs as non-root user
- Read-only filesystem (except /tmp)
- No outbound network access required
- No privileged operations
- Isolated network namespace

## Troubleshooting

**Players report "Connection refused":**
- Verify container is running
- Check port mapping is correct
- Ensure firewall allows port 8088

**Players report "Token expired":**
- This is expected behavior
- They need to modify the token's expiration claim

**Players report getting flag too easily:**
- Verify you deployed the correct version
- Check that hints endpoint is disabled
- Ensure admin verification checks both role and username

## Related Challenges

Players who enjoyed this challenge might also like:
- JWT Key Confusion (RS256 → HS256)
- Weak JWT Secrets
- OAuth Token Manipulation
- Session Token Prediction

## Tags for Platform

`jwt`, `authentication`, `web-security`, `cryptography`, `intermediate`, `tokens`, `base64`, `algorithm-confusion`
