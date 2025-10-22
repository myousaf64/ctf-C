# Token Time Travel - Deployment Guide

## 🚀 Quick Deploy

For CTF organizers ready to deploy this challenge:

### Option 1: Docker Compose (Recommended)

```bash
# Clone and navigate to challenge
cd token_time_travel

# Start the challenge
docker compose up --build -d

# Verify it's running
curl http://localhost:8088/
```

### Option 2: Docker Only

```bash
# Build
docker build -t ctf/token_time_travel .

# Run
docker run -d \
  --name token_time_travel \
  -p 8088:8088 \
  --restart unless-stopped \
  --memory="256m" \
  --cpus="0.5" \
  ctf/token_time_travel

# Check status
docker ps | grep token_time_travel
```

### Option 3: Kubernetes

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: token-time-travel
spec:
  replicas: 1
  selector:
    matchLabels:
      app: token-time-travel
  template:
    metadata:
      labels:
        app: token-time-travel
    spec:
      containers:
      - name: challenge
        image: ctf/token_time_travel:latest
        ports:
        - containerPort: 8088
        resources:
          requests:
            memory: "128Mi"
            cpu: "250m"
          limits:
            memory: "256Mi"
            cpu: "500m"
---
apiVersion: v1
kind: Service
metadata:
  name: token-time-travel
spec:
  type: LoadBalancer
  ports:
  - port: 8088
    targetPort: 8088
  selector:
    app: token-time-travel
```

## 📋 Pre-Deployment Checklist

Before making the challenge live to players:

- [ ] Build succeeds without errors
- [ ] Container starts and runs stable
- [ ] Web interface loads correctly
- [ ] Login endpoint works
- [ ] Token verification works
- [ ] Admin endpoint requires valid token
- [ ] Flag is correct: `42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}`
- [ ] No hints visible in the UI
- [ ] No solution files in public container
- [ ] Logs are working
- [ ] Health check passes
- [ ] Port 8088 accessible
- [ ] SSL/TLS configured (if needed)

## 🧪 Validation

Run the test suite:

```bash
./test.sh
```

Expected output:
```
Test 1: Service availability... ✓ PASS
Test 2: Login endpoint... ✓ PASS
Test 3: Token verification... ✓ PASS
Test 4: Admin access with user token... ✓ PASS (correctly denied)
Test 5: Forging admin token... ✓ PASS
Test 6: Admin access with forged token... ✓ PASS
Test 7: Public key endpoint... ✓ PASS

All tests passed! ✓
```

## 🌐 Platform Configuration

### CTFd

```python
# Add to challenges
name: "Token Time Travel"
category: "Web Security"
value: 300
description: """
You've intercepted a secure authentication system that uses JWT tokens. 
Intelligence suggests there's an admin panel at /api/admin, but you only 
have user-level access.

Can you manipulate time itself to gain administrative privileges?

http://[SERVER_IP]:8088
"""
flags: ["42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}"]
type: "standard"
state: "visible"
```

### rCTF

```json
{
  "name": "Token Time Travel",
  "category": "web",
  "description": "You've intercepted a secure authentication system that uses JWT tokens. Can you gain admin access?\n\nhttp://[SERVER_IP]:8088",
  "points": 300,
  "flag": "42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}",
  "files": []
}
```

## 🔒 Security Isolation

The challenge should be deployed with proper isolation:

```bash
docker run -d \
  --name token_time_travel \
  -p 8088:8088 \
  --read-only \                    # Read-only filesystem
  --tmpfs /tmp:rw,size=10M \       # Temp directory only
  --security-opt=no-new-privileges \
  --cap-drop=ALL \                 # Drop all capabilities
  --network none \                 # No internet access (optional)
  ctf/token_time_travel
```

## 📊 Monitoring

### Health Checks

```bash
# HTTP check
curl -f http://[SERVER_IP]:8088/ || alert

# Docker health
docker inspect token_time_travel | grep -A 3 "Health"
```

### Log Monitoring

```bash
# Follow logs
docker logs -f token_time_travel

# Look for solve events
docker logs token_time_travel | grep "\[SOLVE\]"

# Count solves
docker logs token_time_travel | grep -c "\[SOLVE\]"
```

### Resource Usage

```bash
# Check memory/CPU
docker stats token_time_travel

# Should be under:
# - Memory: 256MB
# - CPU: 50%
```

## 🚨 Troubleshooting

### Challenge Not Accessible

```bash
# Check container is running
docker ps | grep token_time_travel

# Check logs for errors
docker logs token_time_travel

# Verify port mapping
docker port token_time_travel

# Test locally
curl http://localhost:8088/
```

### Container Keeps Restarting

```bash
# View recent logs
docker logs --tail 50 token_time_travel

# Common issues:
# - Port already in use
# - Insufficient memory
# - Missing dependencies
```

### Players Report Issues

**"Can't connect"**
- Verify firewall allows port 8088
- Check container is running
- Test from same network as players

**"Gets errors when submitting token"**
- This is expected for invalid tokens
- Check they're using correct encoding (base64url)
- Verify Authorization header format

**"Flag doesn't work"**
- Verify they got: `42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}`
- Check for copy-paste issues (extra spaces/newlines)
- Flag is case-sensitive

## 🔄 Updates During CTF

### Restart Without Losing State

```bash
# Graceful restart (Docker Compose)
docker compose restart

# Or restart just the container
docker restart token_time_travel
```

### View Live Activity

```bash
# Watch logs in real-time
docker logs -f --tail 20 token_time_travel

# Monitor solves
watch -n 5 'docker logs token_time_travel | grep -c "\[SOLVE\]"'
```

## 📈 Post-CTF Analysis

### Extract Solve Statistics

```bash
# Get all solve events
docker logs token_time_travel | grep "\[SOLVE\]" > solves.log

# Count unique IPs
cat solves.log | grep -o "client_ip.*" | sort -u | wc -l

# View solve times (check container timestamps)
docker logs -t token_time_travel | grep "\[SOLVE\]"
```

## 🔐 Flag Rotation

If you need to change the flag:

1. Edit `app.py`:
```python
FLAG = "42BCN{new_flag_here}"
```

2. Rebuild:
```bash
docker compose down
docker compose up --build -d
```

3. Update on CTF platform

## 📦 Backup & Restore

### Backup Challenge

```bash
# Save container state
docker commit token_time_travel ctf/token_time_travel:backup

# Save image
docker save ctf/token_time_travel:latest | gzip > token_time_travel.tar.gz

# Save logs
docker logs token_time_travel > token_time_travel_logs.txt
```

### Restore Challenge

```bash
# Load image
docker load < token_time_travel.tar.gz

# Start container
docker compose up -d
```

## 🎯 Success Criteria

The challenge is successfully deployed when:

✅ Players can access the web interface  
✅ Login works and returns JWT tokens  
✅ User tokens cannot access `/api/admin`  
✅ Forged admin tokens retrieve the flag  
✅ System is stable under load  
✅ No hints or solutions are accessible  
✅ Monitoring shows solve events  

## 📞 Support

For technical issues during deployment:

1. Check `admin/README.md` for organizer documentation
2. Review logs: `docker logs token_time_travel`
3. Test locally: `./test.sh`
4. Verify configuration in `docker-compose.yml`

## 🎓 Post-CTF Resources

After the CTF ends, share with participants:

- `admin/writeup.md` - Complete solution
- `admin/challenge_spec.md` - Technical details
- `admin/hints.md` - Learning progression

---

**Version:** 1.0  
**Last Updated:** 2025-10-22  
**Status:** Production Ready ✅
