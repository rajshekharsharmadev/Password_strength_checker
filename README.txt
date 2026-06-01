PASSWORD TESTER - ZXCVBN BASED
================================

DESCRIPTION
-----------
This tool checks password strength using the zxcvbn library 
(created by Dropbox). It provides a basic strength assessment 
rather than detailed technical analysis.

WHAT IT DOES
------------
- Estimates password strength (0-4 scale)
- Provides a "guesses" estimate (how many attempts needed to crack)
- Gives a simple feedback message (weak/fair/good/strong)
- Detects common patterns (keyboard sequences, repeated chars, dates)
- Flags common passwords from breach databases

LIMITATIONS
-----------
- NOT a detailed entropy calculator
- Does NOT check against custom dictionary files
- Does NOT provide character-by-character feedback
- Does NOT check for personal info (names, birthdays) unless specified
- Attack time estimates are approximate (based on 10^10 guesses/sec)

HOW TO USE
----------
1. Run the script: python3 password_tester.py
2. Enter a password when prompted
3. Review the score (0-4) and feedback

OUTPUT EXPLANATION
------------------
Score 0: Extremely weak (e.g., "password", "123456")
Score 1: Very weak
Score 2: Weak
Score 3: Reasonably strong
Score 4: Very strong

EXAMPLE OUTPUT
--------------
Password: hello123
Score: 1/4
Crack time: about 1 second
Feedback: Avoid common words and patterns.

REQUIREMENTS
------------
Python 3.x
zxcvbn library (install with: pip install zxcvbn)

FOR MORE DETAILED TESTING
-------------------------
Consider using:
- cracklib (dictionary/entropy checks)
- pwnedpasswords API (breach checking)
- custom regex rules for character requirements

NOTES
-----
No password is completely "uncrackable". Use this tool as 
a basic guide, not a security guarantee. Always pair with:
- Two-factor authentication (2FA)
- Unique passwords per site
- Password manager usage

Thank You!
