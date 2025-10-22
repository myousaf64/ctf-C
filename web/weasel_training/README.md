# Weasel Training - Web Security Interactive Challenges

## 🎯 Overview

**Weasel Training** is a comprehensive, browser-based web security training platform that teaches four fundamental web vulnerabilities through interactive missions. Unlike traditional CTF challenges that require command-line tools, all exercises are completed entirely in the browser, making it perfect for beginners and educational environments.

## 🚀 Quick Start

### Using Docker (Recommended)

```bash
cd web/weasel_training
docker-compose up --build
```

Then visit: **http://localhost:3317**

### Manual Setup

```bash
pip install -r requirements.txt
python app.py
```

## 📚 Training Missions

### Mission 00: Directory Listing Misconfiguration
**Difficulty:** Easy | **Category:** Misconfiguration

**Objective:** Exploit a web server with directory listing enabled to discover and retrieve sensitive files.

**Learning Outcomes:**
- Understanding directory listing vulnerabilities
- Information disclosure risks
- Proper web server configuration

**Solution Path:**
1. Visit `/ex00`
2. Browse the file directory structure
3. Navigate to the "backup" folder
4. Click on `flag.txt` to retrieve the flag

**Flag:** `42BCN{directory_listing_is_dangerous}`

---

### Mission 01: Directory Fuzzing
**Difficulty:** Easy | **Category:** Enumeration

**Objective:** Use directory enumeration techniques to discover hidden paths not linked anywhere on the site.

**Learning Outcomes:**
- Directory enumeration/fuzzing concepts
- HTTP status code analysis (200 vs 404)
- Common wordlist usage
- Real-world tools: dirb, gobuster, ffuf

**Solution Path:**
1. Visit `/ex01`
2. Click "Start Fuzzing" to enumerate directories
3. Watch as the fuzzer tests common directory names
4. The hidden directory `secret_backup` will be found
5. Click on `flag.txt` to retrieve the flag

**Flag:** `42BCN{fuzzing_reveals_hidden_paths}`

---

### Mission 02: Path Traversal
**Difficulty:** Medium | **Category:** Injection

**Objective:** Exploit a file viewer application that doesn't properly validate file paths to access restricted files.

**Learning Outcomes:**
- Path traversal attack techniques
- Input validation importance
- Directory navigation with `../`
- Real-world impact: source code disclosure, credential theft

**Solution Path:**
1. Visit `/ex02`
2. Try viewing a normal file: `welcome.txt`
3. Use path traversal: `../flag.txt`
4. If that doesn't work, go deeper: `../../flag.txt` or `../../../flag.txt`
5. The flag will be displayed when you successfully traverse to it

**Flag:** `42BCN{path_traversal_breaks_barriers}`

**Hint:** Try payloads like:
- `../flag.txt`
- `../../flag.txt`
- `../../../flag.txt`

---

### Mission 03: SQL Injection
**Difficulty:** Medium | **Category:** Injection

**Objective:** Bypass authentication on an admin portal using SQL injection without knowing valid credentials.

**Learning Outcomes:**
- SQL injection fundamentals
- Authentication bypass techniques
- Query construction vulnerabilities
- Defense: parameterized queries/prepared statements
- OWASP Top 10 awareness

**Solution Path:**
1. Visit `/ex03`
2. Understand the vulnerable query: `SELECT * FROM users WHERE username='...' AND password='...'`
3. Use SQL injection payload in username field: `' OR '1'='1`
4. Enter any password
5. Click Login to bypass authentication
6. Flag will be displayed upon successful SQLi

**Flag:** `42BCN{sql_injection_bypasses_auth}`

**Common SQLi Payloads:**
- `' OR '1'='1`
- `' OR 1=1--`
- `admin'--`
- `' OR 'a'='a`

---

## 🛡️ Educational Value

This training platform teaches:

1. **Real-World Vulnerabilities**: All four missions represent actual vulnerabilities found in production systems
2. **OWASP Top 10**: Covers critical web security risks
3. **Hands-On Learning**: Interactive browser-based practice
4. **No Tools Required**: Everything done in the browser (perfect for beginners)
5. **Progressive Difficulty**: Starts easy, builds up complexity
6. **Defense Awareness**: Each mission explains proper security measures

## 🔧 Technical Details

- **Framework:** Flask (Python)
- **Port:** 3317
- **Session Management:** Server-side sessions with secure keys
- **Logging:** Detailed solve logging for educational tracking
- **No Database:** All data in-memory for simplicity

## 📝 For Instructors

### Tracking Student Progress

The application logs all successful flag retrievals:

```
[SOLVE - ex00]
{
  'exercise': 'ex00',
  'client_ip': '172.17.0.1',
  'user_agent': 'Mozilla/5.0...',
  'timestamp': '2025-10-22T10:30:00'
}
```

### Customization

To change flags or difficulty:
1. Edit `FLAG_EX00`, `FLAG_EX01`, etc. in `app.py`
2. Modify wordlists or validation logic as needed
3. Adjust hints in the HTML templates

## 🎓 Comparison with Similar Platforms

| Feature | Weasel Training | Traditional CTF | WebGoat/DVWA |
|---------|----------------|-----------------|--------------|
| Browser-Only | ✅ | ❌ | ⚠️ Partial |
| No Tools Required | ✅ | ❌ | ✅ |
| Interactive UI | ✅ | ❌ | ⚠️ Basic |
| Beginner Friendly | ✅ | ❌ | ✅ |
| Docker Ready | ✅ | ✅ | ✅ |
| Visual Feedback | ✅ | ❌ | ⚠️ Limited |

## 🚨 Security Warning

**⚠️ FOR EDUCATIONAL PURPOSES ONLY**

This application contains intentional security vulnerabilities. Never:
- Deploy this in production
- Expose it to the public internet without isolation
- Use these techniques on systems without authorization
- Share flags or solutions with students before they complete missions

## 🤝 Contributing

Feel free to:
- Add new missions
- Improve UI/UX
- Add more hints
- Translate to other languages
- Create difficulty variations

## 📄 License

Educational use only. Part of the CTF-C cybersecurity training program.

## 🙏 Acknowledgments

Inspired by:
- OWASP WebGoat
- PortSwigger Web Security Academy
- HackTheBox
- Real-world penetration testing experiences

---

**Happy Hacking! 🔐**

*Remember: With great power comes great responsibility. Always hack ethically.*
