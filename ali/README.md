# Ali's CTF Challenges

This directory contains CTF challenges created for the ALI section.

## Challenges

### 1. timing_is_everything
**Port**: 8086  
**Difficulty**: Easy (but AI-resistant)  
**Category**: Web / Interactive  
**Flag**: `42BCN{humans_have_perfect_timing}`

An interactive timing-based challenge that tests human rhythm and pattern recognition. Players must watch a color sequence and reproduce it with natural human timing to get the flag.

**Why AI-Resistant:**
- Requires watching animated visual patterns
- Enforces human-like timing constraints (0.5-2 seconds between actions)
- Session-based state management across multiple requests
- No obvious hints in source code
- Automation is harder than manual solving

**Quick Start:**
```bash
cd timing_is_everything
docker-compose up --build
```

Then visit: http://localhost:8086

**See also:**
- `timing_is_everything/README.md` - Full documentation
- `timing_is_everything/writeup.txt` - Solution walkthrough

---

### 2. command_archaeology
**Port**: 8087  
**Difficulty**: Intermediate  
**Category**: Web Security / Command Injection  
**Flag**: `42BCN{c0mm4nd_1nj3ct10n_m4st3r_42}`

A command injection challenge with blacklist filtering. Players must bypass input validation using encoding and Unix command substitution techniques to read a hidden flag file.

**Why AI-Resistant:**
- Multi-layered defense requiring combined knowledge of several concepts
- Blacklist filters block obvious solutions
- Requires understanding of bash command substitution and base64 encoding
- No single "Google-able" solution - needs creative problem-solving
- Context-specific knowledge of alternative Unix commands
- Trial and error needed to find working payload

**Key Learning Points:**
- Command injection vulnerabilities in web applications
- Blacklist bypass techniques using encoding
- Unix/bash command substitution (`$(...)`)
- Base64 encoding in shell context
- Alternative file-reading commands (tac, nl, strings, etc.)
- Why input validation must use whitelists, not blacklists

**Quick Start:**
```bash
cd command_archaeology
docker-compose up --build
```

Then visit: http://localhost:8087

**See also:**
- `command_archaeology/README.md` - Full documentation
- `command_archaeology/writeup.txt` - Complete solution walkthrough
- Built-in hint system (5 progressive hints in the web interface)

---

### 3. token_time_travel
**Port**: 8088  
**Difficulty**: Intermediate  
**Category**: Web Security / JWT / Cryptography  
**Flag**: `42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}`

A JWT (JSON Web Token) manipulation challenge focusing on the "none" algorithm vulnerability. Players must understand JWT structure, modify token claims, and exploit cryptographic weaknesses to gain admin access.

**Why AI-Resistant:**
- Requires hands-on binary data manipulation (base64url encoding)
- Multi-step process requiring live server interaction
- Must test and iterate payloads against running service
- Context-specific knowledge of PyJWT 2.8.0 behavior
- Encoding details matter (base64url vs base64, padding, trailing dots)
- No shortcut - must execute complete exploit chain

**Key Learning Points:**
- JWT structure: header, payload, signature
- Algorithm confusion attacks and "none" algorithm vulnerability
- Base64URL encoding/decoding specifics
- Privilege escalation through token manipulation
- Why proper signature verification is critical
- Real-world CVE (CVE-2015-9235) exploitation

**Quick Start:**
```bash
cd token_time_travel
./run.sh
```

Then visit: http://localhost:8088

**Automated Testing:**
```bash
cd token_time_travel
./test.sh      # Validate challenge is working
./solve.py     # See reference solution
```

**See also:**
- `token_time_travel/README.md` - Quick start guide
- `token_time_travel/challenge_spec.md` - Comprehensive technical documentation
- `token_time_travel/hints.md` - 6-level progressive hint system
- `token_time_travel/writeup.md` - Complete solution walkthrough
- `token_time_travel/SUMMARY.md` - Challenge overview and analysis

---

## Challenge Comparison

| Challenge | Difficulty | Topic | AI-Resistant Method | Solve Time |
|-----------|-----------|-------|---------------------|------------|
| timing_is_everything | Easy | Interactive/Timing | Human timing patterns required | 1-5 min |
| command_archaeology | Intermediate | Command Injection | Multi-step encoding + Unix knowledge | 15-30 min |
| token_time_travel | Intermediate | JWT/Cryptography | Hands-on token manipulation | 15-30 min |

## Design Philosophy

These challenges are designed to be:
1. **Educational** - Teach real security concepts and vulnerabilities
2. **AI-resistant** - Require human interaction, hands-on manipulation, or creative problem-solving
3. **Practical** - Based on real-world CVEs and security issues
4. **Progressive** - Include hint systems to support learning
5. **Well-documented** - Comprehensive specs, writeups, and testing tools

---

## Future Challenge Ideas

- CAPTCHA-style challenges (but fair and educational)
- Audio-based challenges (hear pattern, repeat it)
- Multi-user coordination (require two humans to cooperate)
- Physical world integration (QR codes, geolocation)
- Creative problem solving (riddles with contextual clues)
