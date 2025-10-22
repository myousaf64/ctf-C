# Docker Commands Reference

## ⚡ Quick Reference

All commands use the modern `docker compose` (not `docker-compose`).

### Start the Challenge
```bash
docker compose up --build -d
```

### Stop the Challenge
```bash
docker compose down
```

### View Logs
```bash
docker compose logs -f
```

### Restart
```bash
docker compose restart
```

### Check Status
```bash
docker compose ps
```

### Rebuild and Restart
```bash
docker compose down
docker compose up --build -d
```

## 📝 Note

Modern Docker includes `compose` as a built-in command. The older `docker-compose` (with hyphen) is deprecated but may still work on some systems.

If you get errors about `-d` flag, make sure you're using:
- ✅ `docker compose up --build -d`
- ❌ NOT `docker compose -d --build`

The `-d` flag (detached mode) must come after the command, not before.
