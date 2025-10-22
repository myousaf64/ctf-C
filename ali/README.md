# Ali's CTF Challenges

This directory contains CTF challenges created for the ALI section.

## Challenges

### 1. timing_is_everything
**Port**: 8086  
**Difficulty**: Easy (but AI-resistant)  
**Category**: Web / Interactive  
**Flag**: `flag{humans_have_perfect_timing}`

An interactive timing-based challenge that tests human rhythm and pattern recognition. Players must watch a color sequence and reproduce it with natural human timing to get the flag.

**Why AI-Resistant:**
- Requires watching animated visual patterns
- Enforces human-like timing constraints (0.5-2 seconds between actions)
- Session-based state management across multiple requests
- No obvious hints in source code
- Automation is harder than manual solving

**Quick Start:**
```bash
cd timing_is_everything
docker-compose up --build
```

Then visit: http://localhost:8086

**See also:**
- `timing_is_everything/README.md` - Full documentation
- `timing_is_everything/writeup.txt` - Solution walkthrough
- `CHALLENGE_COMPARISON.md` - Comparison with other challenges

---

## Design Philosophy

These challenges are designed to be:
1. **Easy for humans** - Solvable in under 1 minute with basic web knowledge
2. **Hard for AI** - Require human interaction, intuition, or physical timing
3. **Educational** - Teach real security concepts
4. **Fun** - Interactive and engaging, not just code analysis

---

## Future Challenge Ideas

- CAPTCHA-style challenges (but fair and educational)
- Audio-based challenges (hear pattern, repeat it)
- Multi-user coordination (require two humans to cooperate)
- Physical world integration (QR codes, geolocation)
- Creative problem solving (riddles with contextual clues)
