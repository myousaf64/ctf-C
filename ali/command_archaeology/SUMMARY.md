# 🎯 Command Archaeology - CTF Challenge Summary

## ✅ Challenge Created Successfully!

A new intermediate-level, AI-resistant CTF challenge has been created in the `ali/` directory.

---

## 📋 Challenge Overview

**Name:** Command Archaeology  
**Category:** Web Security / Command Injection  
**Difficulty:** Intermediate  
**Port:** 8087  
**Flag:** `42BCN{c0mm4nd_1nj3ct10n_m4st3r_42}`  

### Concept
A file analysis web service with a command injection vulnerability hidden behind multiple layers of blacklist filtering. Players must use encoding and Unix command techniques to bypass filters and retrieve the flag.

---

## 🎓 Learning Objectives

1. **Command Injection:** Understanding OS command injection vulnerabilities
2. **Blacklist Bypassing:** Techniques to evade pattern-based filtering
3. **Encoding:** Using base64 to obfuscate malicious payloads
4. **Unix Skills:** Command substitution, alternative commands, bash syntax
5. **Secure Coding:** Proper subprocess usage and input validation

---

## 🤖 AI-Resistance Features

### Why This Challenge Resists AI Solutions:

1. **Multi-Step Reasoning Chain**
   - Must identify vulnerability
   - Recognize blacklist limitations
   - Know bash-specific base64 syntax
   - Find alternative Unix commands
   - Combine all techniques

2. **Context-Specific Knowledge**
   - Bash here-string syntax (`<<<`) is obscure
   - Alternative commands (`tac`, `nl`) not obvious
   - Base64 in shell context (not Python)
   - Command substitution execution order

3. **No Direct Code Solution**
   - Flag in file system, not hardcoded
   - Blacklist blocks obvious exploits
   - Source code doesn't reveal bypass method

4. **Trial-and-Error Required**
   - Must test payloads against live server
   - Error messages guide but don't solve
   - Iterative refinement needed

5. **Creative Problem-Solving**
   - Multiple valid solutions exist
   - Requires lateral thinking
   - Encoding strategy must be chosen

---

## 📁 Files Created

```
ali/command_archaeology/
├── app.py                    # Flask application (vulnerable)
├── templates/
│   └── index.html           # Professional web interface
├── Dockerfile               # Container configuration
├── docker-compose.yml       # Docker Compose setup
├── requirements.txt         # Python dependencies
├── README.md               # Setup and overview
├── writeup.txt             # Complete solution (multiple methods)
├── hints.md                # Progressive hint system (5 levels)
├── challenge_spec.md       # Technical specifications
├── COMPARISON.md           # Comparison with other challenges
├── run.sh                  # Quick start script
├── test.sh                 # Automated test suite
├── solve.py                # Automated exploitation script
└── .dockerignore           # Docker ignore patterns
```

**Total:** 13 files created

---

## 🚀 Quick Start

### Option 1: Using the run script (Recommended)
```bash
cd ali/command_archaeology
chmod +x run.sh
./run.sh
```

### Option 2: Manual Docker Compose
```bash
cd ali/command_archaeology
docker-compose up --build
```

### Option 3: Direct Docker
```bash
cd ali/command_archaeology
docker build -t command_archaeology .
docker run -p 8087:8087 command_archaeology
```

Then visit: **http://localhost:8087**

---

## 🎯 Solution Preview

The challenge requires chaining multiple techniques:

### The Vulnerable Code
```python
cmd = f"file {filename}"
subprocess.run(cmd, shell=True, ...)  # Command injection!
```

### The Blacklist (Bypassable)
```python
BLACKLIST = ['cat', 'flag', 'txt', 'grep', '&&', '||', ';', '|', ...]
```

### The Exploit
```bash
# 1. Encode the command to bypass blacklist
echo "tac /app/data/secret_flag.txt" | base64
# Result: dGFjIC9hcHAvZGF0YS9zZWNyZXRfZmxhZy50eHQK

# 2. Use command substitution with base64 decoding
sample.txt $(base64 -d<<<dGFjIC9hcHAvZGF0YS9zZWNyZXRfZmxhZy50eHQK)

# 3. Submit this payload to get: 42BCN{c0mm4nd_1nj3ct10n_m4st3r_42}
```

---

## 🎨 Features

### Web Interface
- Modern, cyberpunk-themed design
- Interactive file analyzer
- Built-in hint system (5 progressive hints)
- Real-time feedback
- Professional error handling

### Security Features (Intentional Vulnerabilities)
- Command injection via `shell=True`
- Bypassable blacklist filtering
- Multiple exploitation paths
- Educational error messages

### Documentation
- Comprehensive README
- Detailed writeup with 5+ solutions
- Progressive hint system
- Technical specification document
- Comparison with other challenges
- Automated testing suite

---

## 🧪 Testing

### Run the test suite:
```bash
cd ali/command_archaeology
chmod +x test.sh
./test.sh
```

### Run the automated solver:
```bash
cd ali/command_archaeology
python3 solve.py
```

Tests include:
- ✅ Basic functionality
- ✅ Blacklist enforcement
- ✅ Command substitution
- ✅ Flag extraction (multiple methods)
- ✅ Hint system
- ✅ Error handling

---

## 📊 Comparison with Existing Challenges

### timing_is_everything (Easy)
- **Focus:** Human vs Bot detection
- **Type:** Interactive timing
- **Skills:** Observation, timing

### command_archaeology (Intermediate) ⭐ NEW
- **Focus:** Command injection exploitation
- **Type:** Web security vulnerability
- **Skills:** Unix, encoding, web security, bypass techniques

### Key Differences:
- **Real vulnerability** vs interactive game
- **Server-side** vs client-side
- **Multi-layered** vs single concept
- **Unix knowledge** vs visual patterns
- **Intermediate** vs beginner

---

## 🎓 Educational Value

### Before This Challenge:
- Heavy focus on web basics
- Mostly client-side manipulation
- Limited server-side exploitation

### After This Challenge:
- ✅ Balanced client/server challenges
- ✅ Unix/Linux system knowledge
- ✅ Real vulnerability exploitation
- ✅ Advanced bypass techniques
- ✅ Intermediate difficulty level
- ✅ Command injection coverage

---

## 📚 Documentation Highlights

### 1. Progressive Hint System (hints.md)
Five levels of hints from basic to complete solution:
- Hint 1: Understanding the vulnerability
- Hint 2: Command substitution basics
- Hint 3: Base64 bypass technique
- Hint 4: Alternative file-reading commands
- Hint 5: Complete payload structure

### 2. Multiple Solutions (writeup.txt)
Five different exploitation methods documented:
- Using `tac` command
- Using `nl` command
- Using `strings` command
- Using `pr` command
- Using wildcards with encoding

### 3. Comprehensive Testing (test.sh)
- Basic functionality tests
- Blacklist enforcement tests
- Command substitution tests
- Flag extraction tests (3 methods)
- Hint system tests
- Error handling tests

---

## 🔒 Security Considerations

### Intentional Vulnerabilities (For CTF):
- ✅ Command injection via `shell=True`
- ✅ Insufficient input validation (blacklist)
- ✅ Trust of user input in system commands

### Unintentional Protection:
- ✅ Container isolation (prevents system compromise)
- ✅ Timeout prevents DoS
- ✅ No sensitive data except CTF flag
- ✅ Read-only filesystem where possible

### Production Remediation:
Complete secure version documented in `challenge_spec.md`:
- Use `shell=False`
- Use list arguments
- Implement whitelist validation
- Path validation and sanitization

---

## 🎯 Success Criteria

Players successfully complete the challenge when they:
1. ✅ Identify the command injection vulnerability
2. ✅ Understand the blacklist limitations
3. ✅ Learn about base64 encoding in bash
4. ✅ Discover alternative file-reading commands
5. ✅ Combine techniques into working payload
6. ✅ Extract the flag: `42BCN{c0mm4nd_1nj3ct10n_m4st3r_42}`

---

## 🌟 Unique Selling Points

1. **Real-World Relevance:** Based on actual CVE patterns
2. **Multi-Layered Learning:** Combines 5+ security concepts
3. **Multiple Solutions:** Encourages creativity
4. **Progressive Difficulty:** Easy to start, challenging to complete
5. **Comprehensive Docs:** 5-tier hints, detailed writeup, spec docs
6. **AI-Resistant:** Requires specific knowledge combination
7. **Intermediate Level:** Fills gap between easy and hard challenges
8. **Unix Focus:** Teaches valuable Linux/bash skills

---

## 📈 Difficulty Progression Path

For learners, recommended order:
1. **weasel_cookie_challenge** - Cookie basics (Easy)
2. **weasel_header_challenge** - HTTP concepts (Easy)
3. **timing_is_everything** - Interactive security (Easy)
4. **weasel_sqli_portal** - Injection basics (Medium)
5. **command_archaeology** - Advanced injection (Intermediate) ⭐
6. (Future challenges) - Advanced techniques

---

## 🔧 Technical Stack

- **Backend:** Python 3.11 + Flask 3.0.0
- **Frontend:** Vanilla JavaScript + HTML5 + CSS3
- **Container:** Docker + Docker Compose
- **Testing:** Bash scripts + Python automation
- **Documentation:** Markdown

---

## ✨ Challenge Ready to Use!

The challenge is **production-ready** with:
- ✅ Fully functional web application
- ✅ Docker containerization
- ✅ Comprehensive documentation
- ✅ Automated testing
- ✅ Multiple solution paths
- ✅ Progressive hint system
- ✅ Professional UI/UX
- ✅ AI-resistant design

---

## 🎉 Summary

**command_archaeology** successfully delivers:

✅ **Different** from timing_is_everything (command injection vs timing)  
✅ **Intermediate** difficulty level  
✅ **AI-resistant** through multi-layered complexity  
✅ **Single topic focus** (Command Injection + Unix)  
✅ **Web security** coverage  
✅ **Educational value** with real-world relevance  
✅ **Complete documentation** and testing  

**The challenge is ready for deployment and testing!** 🚀
