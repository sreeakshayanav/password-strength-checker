# Password Strength Checker

A small beginner-friendly Python project that checks some basic password-strength rules.

## What does it do?

The program checks whether a password:

1. Has at least 8 characters.
2. Contains an uppercase letter.
3. Contains a lowercase letter.
4. Contains a number.
5. Contains a special character.

It then displays which checks passed and gives a simple result: **Weak**, **Moderate**, or **Strong**.

## What I used

- Python
- Basic functions
- `if` statements and loops
- String methods

## How to run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in a terminal.
4. Run:

   ```bash
   python main.py
   ```

## Example

```text
===== PASSWORD STRENGTH CHECKER =====
Your password is checked locally and is not saved.

Enter a password to check: Example123!

--- Check results ---
At least 8 characters: Pass
Contains an uppercase letter: Pass
Contains a lowercase letter: Pass
Contains a number: Pass
Contains a special character: Pass

Overall strength: Strong
Tip: Use a long, unique password. Never share your real password.
```

## Note

This is a small learning project, not a complete password-security tool. It checks a few basic rules only. It does not test passwords against leaked-password databases or estimate how quickly they could be guessed. Do not enter a password that you actually use for an important account.
