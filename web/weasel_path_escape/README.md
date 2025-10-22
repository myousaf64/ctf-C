# Weasel Path Escape - CTF Challenge

## Challenge Description

You've found a document viewer application that allows users to read files from a public directory. The application accepts filenames as URL parameters, but the input validation might have weaknesses.

**Objective:** Exploit path traversal to access files outside the intended directory and retrieve the flag.

## Difficulty
Medium

## Category
Web Security - Path Traversal

## Challenge Info
- **Port:** 3402
- **URL:** http://localhost:3402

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

## How to Test

### Normal Usage
```
http://localhost:3402/view?file=welcome.txt
```

### Path Traversal Attempts
```
http://localhost:3402/view?file=../flag.txt
http://localhost:3402/view?file=../../flag.txt
http://localhost:3402/view?file=../../../flag.txt
```

## Hints

<details>
<summary>Hint 1</summary>
Use ../ to navigate up directory levels
</details>

<details>
<summary>Hint 2</summary>
The flag file is named flag.txt
</details>

<details>
<summary>Hint 3</summary>
Try: ../../../flag.txt
</details>

## Flag Format
`42BCN{...}`

## Learning Objectives

- Understanding path traversal vulnerabilities
- File path manipulation techniques
- Impact of insufficient input validation
- Proper file access controls

## Tags
`web` `path-traversal` `directory-traversal` `lfi` `medium`
