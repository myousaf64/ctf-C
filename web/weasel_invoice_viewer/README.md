# Weasel Invoice Viewer - CTF Challenge

## Challenge Description

A billing portal allows users to view their invoices after logging in. You have access to regular user accounts, but there's an admin account with sensitive information in their invoices.

**Objective:** Find a way to access the admin's invoice without knowing admin credentials.

## Difficulty
Easy-Medium

## Category
Web Security - IDOR (Insecure Direct Object Reference)

## Challenge Info
- **Port:** 3404
- **URL:** http://localhost:3404

## Running the Challenge

### Docker (Recommended)
```bash
docker-compose up --build
```

### Manual
```bash
pip install -r requirements.txt
python app.py
```

## Test Accounts

| Username | Password | Invoices |
|----------|----------|----------|
| john_doe | password123 | 2 invoices |
| jane_smith | password456 | 2 invoices |
| admin | ??? | 1 invoice (contains flag) |

## What is IDOR?

Insecure Direct Object Reference (IDOR) occurs when an application provides direct access to objects based on user input (like an ID parameter) without proper authorization checks.

The application checks **authentication** (who you are) but forgets **authorization** (what you're allowed to access).

## Hints

<details>
<summary>Hint 1</summary>
Log in as a regular user and view your invoices. Pay attention to the URLs.
</details>

<details>
<summary>Hint 2</summary>
Invoice IDs are sequential. Your invoices have certain IDs, but what about other IDs?
</details>

<details>
<summary>Hint 3</summary>
Try accessing /api/invoice/5
</details>

## Flag Format
`42BCN{...}`

## Learning Objectives

- Understanding authorization vs authentication
- Identifying IDOR vulnerabilities
- Exploiting object reference flaws
- Enumeration techniques

## Tags
`web` `idor` `broken-access-control` `authorization` `easy-medium` `owasp-top-10`
