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

## Design Philosophy

These challenges are designed to be:
1. **Easy for humans** - Solvable in under 1 minute with basic web knowledge
2. **Hard for AI** - Require human interaction, intuition, or physical timing
3. **Educational** - Teach real security concepts
4. **Fun** - Interactive and engaging, not just code analysis

---

## Future Challenge Ideas

- CAPTCHA-style challenges (but fair and educational)
- Audio-based challenges (hear pattern, repeat it)
- Multi-user coordination (require two humans to cooperate)
- Physical world integration (QR codes, geolocation)
- Creative problem solving (riddles with contextual clues)
