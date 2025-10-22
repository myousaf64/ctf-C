# Timing is Everything - CTF Challenge

## Challenge Description
A timing-based challenge that requires human interaction and rhythm. Players must follow a visual pattern and reproduce it with proper timing to get the flag.

## Difficulty
**Easy** - but AI-resistant! 🤖🚫

## Category
Web / Interactive

## Why It's AI-Resistant

This challenge is designed to be easy for humans but difficult for AI/bots because:

1. **Visual Pattern Recognition**: Players must watch an animated sequence first
2. **Human Timing**: Clicks must be spaced between 0.5-2 seconds apart (natural human speed)
3. **Session-Based**: Uses Flask sessions to track state across requests
4. **Interactive UI**: Requires browser interaction with visual feedback
5. **Rhythm-Based**: Tests human ability to maintain consistent timing

### AI Challenges:
- AI typically analyzes static content or code
- Timing constraints prevent simple scripting (too fast = bot detection)
- No obvious hints in HTML/JavaScript about exact timing requirements
- Requires observing the pattern first before solving
- Session state management across multiple requests

## Running the Challenge

### Using Docker Compose (Recommended)
```bash
docker-compose up --build
```

Then visit: `http://localhost:8086`

### Manual Setup
```bash
pip install -r requirements.txt
python app.py
```

## Solution Path

1. Visit the challenge URL
2. Read the instructions
3. Click "Start Challenge"
4. Watch the pattern: Red → Blue → Green → Yellow
5. Click the boxes in the same order
6. Maintain human-like timing (0.5-2 seconds between clicks)
7. Click "Submit Sequence"
8. Get the flag!

## Flag
`42BCN{humans_have_perfect_timing}`

## Technical Details

- **Port**: 8086
- **Framework**: Flask
- **Session Management**: Server-side sessions with secure secret key
- **Timing Validation**: Server-side timestamp checking
- **Pattern**: Fixed sequence (Red, Blue, Green, Yellow)

## Educational Value

This challenge teaches:
- Browser automation detection techniques
- Timing-based security mechanisms
- Session management in web applications
- Human vs. bot behavior patterns
- Interactive web application development
