# Weasel SQL Injection Login - CTF Challenge# Weasel SQL Injection Login - CTF Challenge



## Challenge Description## Challenge Description



SecureBank's admin portal has implemented input validation and WAF (Web Application Firewall) rules to prevent SQL injection attacks. However, security through blacklisting is never perfect. Can you find a way to bypass their protections?You've discovered an admin login portal for SecureBank. The authentication system uses SQL queries to verify credentials, but the developers made a critical mistake: they don't sanitize user input before inserting it into SQL queries.



**Objective:** Bypass the authentication system using SQL injection despite the input filters.**Objective:** Use SQL injection to bypass authentication and gain admin access without knowing valid credentials.



## Difficulty## Difficulty

Medium-HardMedium



## Category## Category

Web Security - SQL Injection with WAF BypassWeb Security - SQL Injection



## Challenge Info## Challenge Info

- **Port:** 3403- **Port:** 3403

- **URL:** http://localhost:3403- **URL:** http://localhost:3403



## Running the Challenge## Running the Challenge



### Docker (Recommended)### Docker (Recommended)

```bash```bash

docker-compose up --builddocker-compose up --build

``````



### Manual### Manual

```bash```bash

pip install -r requirements.txtpip install -r requirements.txt

python app.pypython app.py

``````



## What Makes This Harder?## The Vulnerability



This challenge implements realistic security measures:The vulnerable query:

```sql

1. **Input Validation** - Common SQLi keywords are blockedSELECT * FROM users WHERE username='[INPUT]' AND password='[INPUT]'

2. **Pattern Matching** - Classic payloads like `' OR '1'='1` are detected```

3. **Rate Limiting** - Brute force attempts are slowed down

4. **Generic Errors** - No information disclosure about what was blockedSince user input is inserted directly without sanitization, you can manipulate the query logic.

5. **Quote Filtering** - Multiple quotes are blocked

## Solution

Simple SQL injection payloads **will not work**. You need to research advanced bypass techniques.

### Quick Win

## Real-World Context- **Username:** `' OR '1'='1`

- **Password:** `anything`

Modern applications often implement WAF and input validation as defense mechanisms. However:

- Blacklists can never cover all possible attack vectorsThis transforms the query into:

- SQL syntax has many alternative operators and functions```sql

- Creative encoding and syntax variations can bypass filtersSELECT * FROM users WHERE username='' OR '1'='1' AND password='anything'

```

**Famous Bypasses:**

- Using alternative SQL operators (LIKE, REGEXP, BETWEEN, IN)Since `'1'='1'` is always true, authentication is bypassed!

- String concatenation tricks

- Exploiting lesser-known SQL functions## Hints

- Multi-field injection attacks

<details>

## What You'll Learn<summary>Hint 1</summary>

Try adding a single quote (') to break the SQL syntax

- Advanced SQL injection bypass techniques</details>

- WAF evasion strategies

- Alternative SQL operators and syntax<details>

- Real-world penetration testing methodologies<summary>Hint 2</summary>

Use OR to add a condition that's always true

## Tips for Research</details>



- Study SQL operators beyond basic OR/AND<details>

- Look into MySQL/PostgreSQL alternative syntax<summary>Hint 3</summary>

- Research "SQL injection WAF bypass"Payload: ' OR '1'='1

- Think about how SQL queries are constructed</details>

- Consider injection across multiple fields

## Flag Format

## Flag Format`42BCN{...}`



`42BCN{...}`## Learning Objectives


- Understanding SQL injection vulnerabilities
- How to manipulate SQL query logic
- Authentication bypass techniques
- Importance of parameterized queries

## Tags
`web` `sqli` `sql-injection` `authentication-bypass` `medium` `owasp-top-10`
