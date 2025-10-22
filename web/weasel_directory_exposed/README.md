# Weasel Directory Exposed - CTF Challenge

## Challenge Description

You've discovered a corporate file server with directory listing enabled. The administrator thought hiding files in obscure directories would keep them safe, but forgot to disable directory browsing.

**Objective:** Find and retrieve the flag hidden somewhere in the directory structure.

## Difficulty
Easy

## Category
Web Security - Misconfiguration

## Challenge Info
- **Port:** 3400
- **URL:** http://localhost:3400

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

## Hints

<details>
<summary>Hint 1</summary>
Explore all directories, including hidden ones that start with a dot (.)
</details>

<details>
<summary>Hint 2</summary>
Check the .backup directory
</details>

<details>
<summary>Hint 3</summary>
Look for a file named flag.txt
</details>

## Flag Format
`42BCN{...}`

## Learning Objectives

- Understanding directory listing vulnerabilities
- Information disclosure risks
- Importance of proper web server configuration
- How to disable directory browsing

## Tags
`web` `misconfiguration` `directory-listing` `information-disclosure` `easy`
