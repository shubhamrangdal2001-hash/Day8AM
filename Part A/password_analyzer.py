"""
🔐 Password Strength Analyzer & Generator
Cybersecurity Startup — SDE Assignment
"""

import random
import string


# ─────────────────────────────────────────────
#  CONSTANTS
# ─────────────────────────────────────────────
SPECIAL_CHARS = "!@#$%^&*"
MAX_SCORE     = 7

STRENGTH_RATINGS = {
    (0, 2): "Weak",
    (3, 4): "Medium",
    (5, 6): "Strong",
    (7, 7): "Very Strong",
}


# ─────────────────────────────────────────────
#  HELPER: MAP SCORE → RATING LABEL
# ─────────────────────────────────────────────
def get_rating(score: int) -> str:
    for (low, high), label in STRENGTH_RATINGS.items():
        if low <= score <= high:
            return label
    return "Very Strong"   # score > 7 (edge-case guard)


# ─────────────────────────────────────────────
#  CORE: ANALYZE PASSWORD
# ─────────────────────────────────────────────
def analyze_password(password: str) -> dict:
    score    = 0
    missing  = []
    details  = {}

    # ── 1. LENGTH SCORING ─────────────────────
    length = len(password)
    if length >= 16:
        score += 3
        details["length"] = f"+3  (≥ 16 chars, got {length})"
    elif length >= 12:
        score += 2
        details["length"] = f"+2  (≥ 12 chars, got {length})"
    elif length >= 8:
        score += 1
        details["length"] = f"+1  (≥ 8 chars, got {length})"
    else:
        details["length"] = f" 0  (< 8 chars — too short)"
        missing.append("at least 8 characters")

    # ── 2. CHARACTER-TYPE CHECKS (for loop) ───
    has_upper   = False
    has_lower   = False
    has_digit   = False
    has_special = False

    for ch in password:           # ← for loop over every character
        if ch.isupper():
            has_upper = True
        if ch.islower():
            has_lower = True
        if ch.isdigit():
            has_digit = True
        if ch in SPECIAL_CHARS:
            has_special = True

    if has_upper:
        score += 1
        details["uppercase"] = "+1  (uppercase letter found)"
    else:
        details["uppercase"] = " 0  (no uppercase letter)"
        missing.append("uppercase letter")

    if has_lower:
        score += 1
        details["lowercase"] = "+1  (lowercase letter found)"
    else:
        details["lowercase"] = " 0  (no lowercase letter)"
        missing.append("lowercase letter")

    if has_digit:
        score += 1
        details["digit"] = "+1  (digit found)"
    else:
        details["digit"] = " 0  (no digit)"
        missing.append("digit")

    if has_special:
        score += 1
        details["special"] = "+1  (special character found)"
    else:
        details["special"] = f" 0  (no special char from {SPECIAL_CHARS})"
        missing.append("special character (!@#$%^&*)")

    # ── 3. NO 3-IN-A-ROW REPEATS (for loop) ──
    no_triple_repeat = True
    for i in range(len(password) - 2):   # ← for loop scanning triplets
        if password[i] == password[i + 1] == password[i + 2]:
            no_triple_repeat = False
            break

    if no_triple_repeat:
        score += 1
        details["no_repeats"] = "+1  (no 3-in-a-row repeated characters)"
    else:
        details["no_repeats"] = " 0  (found 3+ repeated chars in a row)"
        missing.append("avoid 3+ consecutive identical characters")

    return {
        "score":   score,
        "rating":  get_rating(score),
        "missing": missing,
        "details": details,
    }


# ─────────────────────────────────────────────
#  DISPLAY: PRINT ANALYSIS RESULT
# ─────────────────────────────────────────────
def print_analysis(result: dict) -> None:
    score  = result["score"]
    rating = result["rating"]

    print(f"\n  Strength : {score}/{MAX_SCORE}  ({rating})")
    print("  ─────────────────────────────────────")
    for key, desc in result["details"].items():
        label = key.replace("_", " ").capitalize()
        print(f"  {label:<18} {desc}")

    if result["missing"]:
        print(f"\n  ⚠  Missing / Fix  : {', '.join(result['missing'])}")
    else:
        print("\n  ✅  All criteria met!")


# ─────────────────────────────────────────────
#  FEATURE 1: INTERACTIVE ANALYZER (while loop)
# ─────────────────────────────────────────────
def run_analyzer() -> None:
    print("\n" + "═" * 50)
    print("   🔍  PASSWORD STRENGTH ANALYZER")
    print("═" * 50)
    print("  (Keep trying until your password scores ≥ 5)\n")

    attempts = 0

    # ── while loop: keep asking until score ≥ 5 ──
    while True:
        password = input("  Enter password: ").strip()
        attempts += 1

        if not password:
            print("  ⚠  Password cannot be empty. Try again.\n")
            continue

        result = analyze_password(password)
        print_analysis(result)

        if result["score"] >= 5:
            print(f"\n  🎉  Password accepted after {attempts} attempt(s)!")
            print("═" * 50)
            break
        else:
            print("\n  ❌  Too weak — try again...\n")


# ─────────────────────────────────────────────
#  FEATURE 2: SECURE PASSWORD GENERATOR
# ─────────────────────────────────────────────
def generate_password(length: int) -> str:
    """
    Build a random password using a for loop + random.choice().
    Guarantees at least one character from each required category.
    """
    charset = string.ascii_letters + string.digits + string.punctuation

    # Seed with mandatory characters so strength is near-guaranteed
    mandatory = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(SPECIAL_CHARS),
    ]

    # Fill remaining slots with a for loop
    extra = []
    for _ in range(max(0, length - len(mandatory))):   # ← for loop
        extra.append(random.choice(charset))

    password_list = mandatory + extra
    random.shuffle(password_list)          # shuffle to avoid predictable start

    return "".join(password_list)


def run_generator() -> None:
    print("\n" + "═" * 50)
    print("   ⚙️   SECURE PASSWORD GENERATOR")
    print("═" * 50)

    while True:
        try:
            length = int(input("  Desired password length (min 8): ").strip())
            if length < 8:
                print("  ⚠  Length must be at least 8. Setting to 8.\n")
                length = 8
            break
        except ValueError:
            print("  ⚠  Please enter a valid integer.\n")

    password = generate_password(length)
    print(f"\n  Generated Password : {password}")

    result = analyze_password(password)
    print_analysis(result)
    print("═" * 50)


# ─────────────────────────────────────────────
#  MAIN MENU
# ─────────────────────────────────────────────
def main() -> None:
    print("\n" + "╔" + "═" * 48 + "╗")
    print("║   🔐  Password Strength Analyzer & Generator  ║")
    print("╚" + "═" * 48 + "╝")

    while True:
        print("\n  Choose an option:")
        print("  [1]  Analyze a password")
        print("  [2]  Generate a secure password")
        print("  [3]  Exit")

        choice = input("\n  Your choice: ").strip()

        if choice == "1":
            run_analyzer()
        elif choice == "2":
            run_generator()
        elif choice == "3":
            print("\n  👋  Goodbye! Stay secure.\n")
            break
        else:
            print("  ⚠  Invalid choice. Enter 1, 2, or 3.")


# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
