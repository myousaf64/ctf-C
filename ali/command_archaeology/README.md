# Command Archaeology - CTF Challenge

**Category:** Web Security / Command Injection  
**Difficulty:** Intermediate  
**Flag:** `42BCN{c0mm4nd_1nj3ct10n_m4st3r_42}`

## Description

Command Archaeology is a file analysis web service that uses the Unix `file` command to determine file types. However, the application has a command injection vulnerability hidden behind multiple layers of input filtering.

## Challenge Overview

Players must:
1. Identify the command injection vulnerability
2. Understand bash command substitution `$()`
3. Bypass the blacklist filters (which block &&, ||, ;, | but not cat)
4. Read the flag file using command substitution

## Why This is AI-Resistant

1. **Requires Interactive Testing**: 
   - Can't solve by just reading source code
   - Must test payloads against live server
   - Need to observe what filters block

2. **Non-Obvious Bypass Method**: 
   - Common injection patterns (`&&`, `||`, `;`, `|`) are blocked
   - Must know about bash command substitution `$()`
   - Less documented than traditional injection methods

3. **Context-Specific Knowledge**: 
   - Generic command injection payloads won't work
   - Needs specific knowledge of bash syntax
   - Must understand command substitution execution

4. **No Single Google-able Solution**: 
   - Multiple valid approaches exist
   - Requires combining concepts
   - Encourages experimentation and testing

## Running the Challenge

### Using Docker Compose (Recommended)
```bash
docker-compose up --build
```

Access at: `http://localhost:8087`

### Using Docker
```bash
docker build -t command_archaeology .
docker run --rm -p 8087:8087 command_archaeology
```

### Local Development
```bash
pip install -r requirements.txt
python app.py
```

## Learning Objectives

- Understanding command injection vulnerabilities
- Bypassing input validation and blacklists
- Using encoding to obfuscate payloads
- Unix command substitution techniques
- Importance of input sanitization in web applications

## Security Concepts Covered

1. **Command Injection**: OS command injection via unsanitized input
2. **Blacklist Bypassing**: Understanding limitations of blacklist filtering
3. **Command Substitution**: Bash `$(...)` syntax for command execution
4. **Input Validation**: Why blacklists are insufficient for security
5. **Secure Coding**: Proper use of subprocess module in Python

## Hints System

The challenge includes a built-in hint system (5 progressive hints):
- Click "Get Hint" button in the web interface
- Each hint reveals more information
- Designed to guide without giving away the complete solution

## Files Structure

```
command_archaeology/
├── app.py                 # Main Flask application (vulnerable)
├── templates/
│   └── index.html        # Web interface
├── Dockerfile            # Container configuration
├── docker-compose.yml    # Docker Compose setup
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── writeup.txt          # Complete solution walkthrough
```

## Difficulty Rating

- **Easy** for experienced CTF players familiar with command injection
- **Intermediate** for web security learners
- **Challenging** for beginners and AI assistants without specific CTF knowledge

## Tags

`command-injection`, `web-security`, `blacklist-bypass`, `encoding`, `unix`, `bash`, `intermediate`
