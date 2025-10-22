# Weasel Admin Action - CSRF Challenge# Weasel Admin Action - CSRF Challenge



**Difficulty:** Medium  **Difficulty:** Medium  

**Port:** 3406  **Port:** 3406  

**Category:** Web Security - Cross-Site Request Forgery (CSRF)**Category:** Web Security - Cross-Site Request Forgery (CSRF)



## Challenge Description## Challenge Description



A web portal allows users to update their email addresses. The admin account holds the flag, but you don't know the admin's password. Find another way to change the admin's email and capture the flag.A web portal allows users to update their email addresses. The admin account holds the flag, but you don't know the admin's password. Find another way to change the admin's email and capture the flag.



## Objective## Objective



Change the admin's email address to retrieve the flag.Change the admin's email address to retrieve the flag.



## Test Accounts## Test Accounts



- **Admin Account:**- **Admin Account:**

  - Username: admin  - Username: admin

  - Password: admin123  - Password: admin123

    

- **User Account:**- **User Account:**

  - Username: victim  - Username: victim

  - Password: victim123  - Password: victim123



## Getting Started## Getting Started



1. Start the challenge:1. Start the challenge:

   ```bash   ```bash

   docker-compose up --build   docker-compose up --build

   ```   ```



2. Access the application:2. Access the application:

   ```   ```

   http://localhost:3406   http://localhost:3406

   ```   ```



3. Explore the application and figure out how to change the admin's email3. Explore the application and figure out how to change the admin's email



## What You'll Learn<details>

<summary>Hint 3: Crafting the Attack</summary>

- Cross-Site Request Forgery (CSRF) exploitationYou need to create an HTML page with a form that automatically submits to `/change-email`. The `/external-site` endpoint provides an example.

- How browsers handle cookies and authentication</details>

- Creating malicious HTML pages

- Web application security testing<details>

<summary>Hint 4: Testing the Exploit</summary>

## Real-World Context1. Log in as admin in one browser window

2. Visit `/external-site` (or create your own malicious page)

CSRF is part of OWASP Top 10 (A01:2021 - Broken Access Control). Attackers can exploit CSRF to:3. The form will auto-submit, changing the admin's email

- Change passwords or email addresses4. The new email must contain "attacker", "hacker", or "pwned" to trigger the flag

- Transfer funds</details>

- Delete accounts

- Modify settings## What You'll Learn

- Perform unauthorized actions

- **CSRF Fundamentals:** How browsers automatically send cookies with requests

## Flag Format- **Attack Vectors:** Creating malicious pages that exploit authenticated sessions

- **Social Engineering:** Understanding how victims are tricked into visiting malicious sites

`42BCN{...}`- **Defense Mechanisms:** CSRF tokens, SameSite cookies, Origin validation


## Real-World Context

CSRF is ranked in OWASP Top 10 (historically A05, now part of A01:2021). Real-world impacts include:

**Famous CSRF Attacks:**
- **YouTube (2008):** CSRF allowed attackers to perform actions on behalf of logged-in users
- **Netflix (2006):** CSRF enabled changing account details and adding movies to queues
- **ING Direct (2008):** CSRF vulnerability allowed unauthorized money transfers
- **Gmail (2007):** CSRF filter bypass allowed unauthorized email forwarding

**Common Targets:**
- Password changes
- Email address changes
- Fund transfers
- Account deletions
- Privilege escalations
- Settings modifications

## Challenge Scenario

In this challenge, you simulate both the attacker and victim:
1. Log in as admin (the victim)
2. Visit an external malicious page (your attack)
3. The page auto-submits a form to change the admin's email
4. Since the admin is authenticated, the request succeeds

In real attacks, the attacker would trick the victim into visiting the malicious page through phishing, social media, forum posts, etc.

## Flag Format

`42BCN{...}`
