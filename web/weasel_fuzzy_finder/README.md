# Weasel Fuzzy Finder - CTF Challenge

## Challenge Description

You're investigating TechCorp Industries' website. The navigation menu shows only a few pages, but intelligence suggests there are hidden directories containing sensitive information.

**Objective:** Use directory enumeration (fuzzing) to discover the hidden path and retrieve the flag.

## Difficulty
Easy

## Category
Web Security - Enumeration

## Challenge Info
- **Port:** 3401
- **URL:** http://localhost:3401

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

## Solution Methods

### Method 1: Manual Testing
Try common directory names:
- /admin
- /backup
- /archive
- /old
- /test
- /dev
- Think about year-based archives...

### Method 2: Automated Fuzzing

Using **dirb**:
```bash
dirb http://localhost:3401 /usr/share/wordlists/dirb/common.txt
```

Using **gobuster**:
```bash
gobuster dir -u http://localhost:3401 -w /usr/share/wordlists/dirb/common.txt
```

Using **ffuf**:
```bash
ffuf -u http://localhost:3401/FUZZ -w /usr/share/wordlists/dirb/common.txt
```

## Hints

<details>
<summary>Hint 1</summary>
Think about archived content from previous years
</details>

<details>
<summary>Hint 2</summary>
Try: archived_projects_[YEAR]
</details>

<details>
<summary>Hint 3</summary>
The path is: /archived_projects_2024
</details>

## Flag Format
`42BCN{...}`

## Learning Objectives

- Directory enumeration techniques
- Using fuzzing tools (dirb, gobuster, ffuf)
- Understanding HTTP status codes
- Discovering hidden content on web applications

## Tags
`web` `enumeration` `fuzzing` `directory-busting` `easy`
