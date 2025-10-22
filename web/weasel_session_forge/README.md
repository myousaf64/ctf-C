# Weasel Session Forge - Insecure Deserialization Challenge

**Difficulty:** Medium-Hard  
**Port:** 3405  
**Category:** Web Security - Insecure Deserialization

## Challenge Description

Session Forge is a web application that uses session-based authentication. The developers chose to serialize session objects and store them in cookies for stateless authentication. Can you find a way to escalate your privileges?

## Objective

Access the admin panel at `/admin` to retrieve the flag.

## Test Accounts

- **Username:** guest  
- **Password:** guest123  
- **Role:** user (cannot access admin panel)

## Getting Started

1. Start the challenge:
   ```bash
   docker-compose up --build
   ```

2. Access the application:
   ```
   http://localhost:3405
   ```

3. Log in with the test account and explore

## Hints

<details>
<summary>Hint 1: Understanding Sessions</summary>
Visit the `/debug` endpoint after logging in to see how session data is structured.
</details>

<details>
<summary>Hint 2: What is Pickle?</summary>
The session cookie contains a base64-encoded Python pickle object. Research "Python pickle deserialization vulnerabilities".
</details>

<details>
<summary>Hint 3: Session Structure</summary>
The UserSession class has three attributes: username, role, and authenticated. What would happen if you changed the role to "admin"?
</details>

<details>
<summary>Hint 4: Creating Your Own Session</summary>
You can create your own UserSession object with role="admin", pickle it, encode it, and replace your cookie.
</details>

## What You'll Learn

- **Insecure Deserialization:** Understanding why deserializing untrusted data is dangerous
- **Python Pickle Security:** How pickle can execute arbitrary code during deserialization
- **Session Manipulation:** Techniques for modifying client-side session data
- **Privilege Escalation:** How improper session handling leads to unauthorized access

## Real-World Context

Insecure deserialization is a critical vulnerability (OWASP A08:2021). Many applications use serialization for:
- Session management
- Caching mechanisms
- Inter-process communication
- API data exchange

When deserialization is performed on untrusted data without proper validation, attackers can:
- Execute arbitrary code
- Escalate privileges
- Bypass authentication
- Perform remote code execution (RCE)

**Famous Examples:**
- Apache Struts vulnerability (Equifax breach 2017)
- Java deserialization attacks affecting major frameworks
- Ruby on Rails YAML deserialization (CVE-2013-0156)

## Flag Format

`42BCN{...}`
