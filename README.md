# CTF Challenge Platform

A comprehensive Capture The Flag (CTF) challenge platform featuring web security and interactive challenges. This platform provides a complete environment for practicing various security concepts through hands-on challenges.

## 🎯 Overview

This repository contains a collection of CTF challenges organized into two main categories:
- **Web Challenges**: HTTP security, SQL injection, XSS, session management, and more
- **ALI Challenges**: Interactive, timing-based, and cryptographic challenges

All challenges are containerized using Docker for easy deployment and isolated execution.

## ✨ Features

- 🐳 **Docker-based**: All challenges run in isolated containers
- 🚀 **Easy Management**: Simple script to start/stop all challenges
- 📚 **Educational**: Each challenge includes documentation and hints
- 🔒 **Security-focused**: Learn real-world vulnerabilities and exploitation techniques
- 🎓 **Progressive Difficulty**: Challenges range from beginner to intermediate

## 📋 Prerequisites

Before running the challenges, ensure you have the following installed:

- [Docker](https://docs.docker.com/get-docker/) (version 20.10+)
- [Docker Compose](https://docs.docker.com/compose/install/) (version 2.0+)
- Bash shell (Linux/macOS/WSL)

## 🚀 Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ctf-C
   ```

2. **Start all challenges**
   ```bash
   ./ctf-manager.sh start
   ```

3. **View challenge URLs**
   ```bash
   ./ctf-manager.sh urls
   ```

4. **Stop all challenges**
   ```bash
   ./ctf-manager.sh stop
   ```

## 🎮 Available Challenges

### Web Challenges (Category: WEB)

| Challenge | Port | Difficulty | Description |
|-----------|------|------------|-------------|
| **weasel_fuzzy_finder** | 3401 | Easy | Directory enumeration and fuzzing |
| **weasel_sqli_login** | 3403 | Easy | SQL injection in login forms |
| **weasel_invoice_viewer** | 3404 | Intermediate | SQL injection with data extraction |
| **weasel_session_forge** | 3405 | Intermediate | Session manipulation and forgery |
| **weasel_admin_action** | 3406 | Intermediate | Privilege escalation techniques |
| **weasel_cookie_challenge** | 5000 | Easy | Cookie manipulation |
| **weasel_header_challenge** | 5001 | Easy | HTTP header manipulation |
| **weasel_sqli_portal** | 5002 | Intermediate | Advanced SQL injection |
| **weasel_admin_not_quite** | 8080 | Easy | Authentication bypass |
| **weasel_robots_never_lie** | 8084 | Easy | robots.txt enumeration |
| **weasel_hidden_in_style** | 8085 | Easy | Hidden content in CSS/HTML |

### ALI Challenges (Category: Interactive & Advanced)

| Challenge | Port | Difficulty | Description |
|-----------|------|------------|-------------|
| **timing_is_everything** | 8086 | Easy | Interactive timing-based challenge |
| **command_archaeology** | 8087 | Intermediate | Command injection with blacklist bypass |

**Currently Disabled Challenges** (commented out in `docker-compose.yml`):
- weasel_training (Port 3317)
- weasel_directory_exposed (Port 3400)
- weasel_path_escape (Port 3402)
- token_time_travel (Port 8088) - JWT manipulation challenge

> **Note**: To enable disabled challenges, uncomment their service definitions in `docker-compose.yml` and run `./ctf-manager.sh start`.

## 📖 Usage

### CTF Manager Script

The `ctf-manager.sh` script provides convenient management of all challenges:

```bash
# Start all challenges (default action shows help if no command given)
./ctf-manager.sh start

# Stop all challenges
./ctf-manager.sh stop

# Display all challenge URLs
./ctf-manager.sh urls
```

### Running Individual Challenges

To run a specific challenge:

```bash
cd web/weasel_fuzzy_finder
docker-compose up --build
```

Or use Docker Compose from the root:

```bash
docker compose up weasel_fuzzy_finder
```

## 📁 Repository Structure

```
ctf-C/
├── ctf-manager.sh           # Challenge management script
├── docker-compose.yml        # Main Docker Compose configuration
├── web/                      # Web security challenges
│   ├── weasel_fuzzy_finder/
│   ├── weasel_sqli_login/
│   ├── weasel_invoice_viewer/
│   ├── weasel_session_forge/
│   ├── weasel_admin_action/
│   ├── weasel_cookie_challenge/
│   ├── weasel_header_challenge/
│   ├── weasel_sqli_portal/
│   ├── weasel_admin_not_quite/
│   ├── weasel_robots_never_lie/
│   └── weasel_hidden_in_style/
└── ali/                      # ALI category challenges
    ├── timing_is_everything/
    ├── command_archaeology/
    └── token_time_travel/
```

Each challenge directory contains:
- `README.md` - Challenge description and hints
- `Dockerfile` - Container configuration
- `app.py` or similar - Challenge application
- Additional support files and documentation

## 🎓 Learning Path

### Beginner Track
1. weasel_robots_never_lie (Port 8084)
2. weasel_hidden_in_style (Port 8085)
3. weasel_fuzzy_finder (Port 3401)
4. weasel_cookie_challenge (Port 5000)
5. weasel_header_challenge (Port 5001)

### Intermediate Track
1. weasel_sqli_login (Port 3403)
2. command_archaeology (Port 8087)
3. weasel_session_forge (Port 3405)
4. weasel_sqli_portal (Port 5002)

### Advanced Track
1. weasel_invoice_viewer (Port 3404)
2. weasel_admin_action (Port 3406)

## 🔧 Troubleshooting

### Port Conflicts
If you encounter port conflicts:
1. Check running containers: `docker ps`
2. Stop conflicting services
3. Modify port mappings in `docker-compose.yml`

### Container Issues
```bash
# View container logs
docker compose logs <challenge_name>

# Rebuild a specific challenge
docker compose up --build <challenge_name>

# Clean up all containers and volumes
docker compose down -v
```

### Permission Issues
Ensure the script is executable:
```bash
chmod +x ctf-manager.sh
```

## 🌐 Network Configuration

All challenges run on the `ctf_network` Docker bridge network for isolation. Access challenges from your host machine using:
- `localhost:<port>` or
- `<your-ip>:<port>` for network access

## 🤝 Contributing

Contributions are welcome! To add a new challenge:

1. Create a new directory under `web/` or `ali/`
2. Include a `README.md` with challenge description
3. Add a `Dockerfile` for containerization
4. Update `docker-compose.yml` with the new service
5. Test the challenge thoroughly
6. Submit a pull request

### Challenge Guidelines
- Include clear learning objectives
- Provide progressive hints
- Document the solution in a writeup
- Follow the existing challenge structure
- Test in both local and container environments

## 📜 License

This project is intended for educational purposes. Please use responsibly and only on systems you have permission to test.

## 🙏 Acknowledgments

- Challenge categories inspired by real-world CTF competitions
- Educational content designed for security learning
- Community contributions and feedback

## 📧 Support

For issues, questions, or suggestions:
- Open an issue in this repository
- Check individual challenge READMEs for specific documentation

---

**Happy Hacking! 🎯**

*Remember: These challenges are for educational purposes. Always practice ethical hacking and obtain proper authorization before testing security on any system.*
