# Token Time Travel

## Challenge Information

**Category:** Web Security  
**Difficulty:** Intermediate  
**Points:** 300  

## Description

You've intercepted a secure authentication system that uses JWT tokens. Intelligence suggests there's an admin panel, but you only have user-level access.

Can you manipulate time itself to gain administrative privileges?

**Challenge URL:** `http://[SERVER_IP]:8088`

## Deployment

### Production Deployment

```bash
# Build the Docker image
docker build -t token_time_travel .

# Run the container
docker run -d \
  --name token_time_travel \
  -p 8088:8088 \
  --restart unless-stopped \
  token_time_travel

# Check logs
docker logs -f token_time_travel
```

### Using Docker Compose

```bash
docker compose up --build -d
```

## Available Endpoints

- `/` - Challenge interface
- `/api/login` - Authenticate and receive token
- `/api/verify` - Inspect token structure  
- `/api/admin` - Administrative endpoint (protected)
- `/api/pubkey` - Public key information

## Health Check

```bash
curl -f http://localhost:8088/ || exit 1
```

## Troubleshooting

**Container won't start:**
```bash
docker-compose logs
```

**Port already in use:**
```bash
# Edit docker-compose.yml to use different port
ports:
  - "8089:8088"  # Changed from 8088:8088
```

**Check container status:**
```bash
docker ps | grep token_time_travel
```

## Security Notes

This challenge contains intentional vulnerabilities for educational purposes. Do not deploy this in production environments or expose it to untrusted networks without proper isolation.
