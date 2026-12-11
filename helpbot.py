"""
HelpBot - Helpdesk Chatbot with Error Guide
===========================================

A college helpdesk chatbot that:
  1. greets the student and cleans their name,
  2. cleans messy input (extra spaces, random capitals),
  3. recognises five common Python errors and explains them in plain English,
  4. keeps chatting in a loop until the student says goodbye.

Run it with:   python helpbot.py
"""

# ---------------------------------------------------------------------------
# Constants (kept at the top so they are easy to find and change)
# ---------------------------------------------------------------------------

DEFAULT_NAME = "Student"

# Words that end the conversation. A message must MATCH one of these exactly
# (after cleaning). We do not use `in` here, because a pasted error such as
# "SystemExit ... exit" must not accidentally close the chat.
EXIT_WORDS = ("bye", "goodbye", "good bye", "bye bye", "exit", "quit")

GREETING_WORDS = ("hi", "hello", "hey", "namaste")

# Error name -> phrases that signal it. Messages are already lower-case when
# we search, so every phrase here is lower-case too.
# IndentationError is listed first because the word "syntax" can also appear
# in indentation-related messages; checking it first avoids a wrong match.
ERROR_KEYWORDS = {
    "indentationerror": [
        "indentationerror",
        "unexpected indent",
        "expected an indented block",
        "unindent does not match",
    ],
    "syntaxerror": [
        "syntaxerror",
        "invalid syntax",
        "was never closed",
        "unterminated string",
    ],
    "nameerror": [
        "nameerror",
        "is not defined",
    ],
    "typeerror": [
        "typeerror",
        "unsupported operand",
        "can only concatenate",
        "object is not callable",
    ],
    "valueerror": [
        "valueerror",
        "invalid literal",
    ],
}

# Error name -> (title, what it means, how to fix it)
ERROR_EXPLANATIONS = {
    "syntaxerror": (
        "SyntaxError",
        "Python could not understand your code because it breaks the "
        "grammar rules of the language, for example a missing colon, "
        "a missing bracket or a missing quote.",
        "Look at the line number in the message (and the line just above it). "
        "Check for a missing ':' , ')' or quotation mark.",
    ),
    "nameerror": (
        "NameError",
        "You used a variable or function name that Python does not know yet. "
        "Either it was never created or it is spelled differently.",
        "Check the spelling and the capital letters, and make sure the "
        "variable is assigned a value BEFORE the line that uses it.",
    ),
    "typeerror": (
        "TypeError",
        "You used an operation on the wrong kind of data, for example adding "
        "a number to text, or calling something that is not a function.",
        "Convert the values to the same type first, e.g. str(5) or int('5'), "
        "and check you are not using () on a normal variable.",
    ),
    "indentationerror": (
        "IndentationError",
        "The spaces at the start of a line are wrong. Python uses "
        "indentation to know which lines belong inside an if, for, while "
        "or def block.",
        "Indent every line inside a block by the same amount (4 spaces is "
        "standard) and do not mix tabs with spaces.",
    ),
    "valueerror": (
        "ValueError",
        "The type of the value is right, but its content is not acceptable, "
        "for example int('abc') where 'abc' is not a number.",
        "Check what the user typed before converting it. Use .isdigit() or "
        "a try/except block to handle bad input.",
    ),
}


# ---------------------------------------------------------------------------
# Text-cleaning functions
# ---------------------------------------------------------------------------

def clean_name(raw):
    """Return a neatly formatted name.

    strip() removes spaces at both ends, split()/join() squeezes extra spaces
    in the middle, and title() capitalises each word.
    If the result has no letters at all (empty, spaces only, or digits only),
    return DEFAULT_NAME so the bot never greets with a blank or "1234".
    """
    name = " ".join(raw.strip().split()).title()
    if not any(ch.isalpha() for ch in name):
        return DEFAULT_NAME
    return name


def clean_message(raw):
    """Return the student's message in a standard form for matching.

    strip() removes outer spaces, lower() removes capital-letter differences,
    and split()/join() collapses repeated spaces. After this,
    "  NameError:   X is NOT defined " becomes "nameerror: x is not defined".
    """
    return " ".join(raw.strip().lower().split())


# ---------------------------------------------------------------------------
# Understanding the message
# ---------------------------------------------------------------------------

def is_goodbye(message):
    """Return True if the cleaned message is a goodbye word.

    Trailing punctuation such as "bye!" is ignored. Exact matching is used
    on purpose (see EXIT_WORDS).
    """
    return message.strip("!.?, ") in EXIT_WORDS


def detect_error(message):
    """Return the error key (e.g. 'nameerror') found in the message, or None.

    Uses the `in` operator to look for each keyword phrase inside the
    cleaned message.
    """
    for error_key, phrases in ERROR_KEYWORDS.items():
        for phrase in phrases:
            if phrase in message:
                return error_key
    return None


def explain_error(error_key):
    """Build the plain-English explanation text for one error type."""
    title, meaning, fix = ERROR_EXPLANATIONS[error_key]
    return (
        f"That looks like a {title}.\n"
        f"  What it means: {meaning}\n"
        f"  How to fix it: {fix}"
    )


def get_reply(message):
    """Decide what HelpBot should say for one CLEANED message."""
    if message == "":
        return "I did not catch that. Please type a question or paste an error."

    error_key = detect_error(message)
    if error_key is not None:
        return explain_error(error_key)

    words = message.split()
    if any(greet in words for greet in GREETING_WORDS):
        return "Hello! Paste a Python error message and I will explain it."

    if "help" in words:
        return ("I can explain SyntaxError, NameError, TypeError, "
                "IndentationError and ValueError. Paste one to try!")

    return ("Sorry, I do not recognise that error. I currently know "
            "SyntaxError, NameError, TypeError, IndentationError and "
            "ValueError. Please check the spelling or ask your teacher.")


# ---------------------------------------------------------------------------
# Main program loop
# ---------------------------------------------------------------------------

def main():
    """Run the interactive chat until the student says goodbye."""
    print("=" * 56)
    print("  HelpBot - College Helpdesk (Python Error Guide)")
    print("  Type 'bye' to end the chat.")
    print("=" * 56)

    try:
        name = clean_name(input("HelpBot: Hi! What is your name? "))
        print(f"HelpBot: Nice to meet you, {name}! Paste a Python error "
              f"and I will explain it.")

        while True:
            message = clean_message(input(f"{name}: "))
            if is_goodbye(message):
                print(f"HelpBot: Goodbye, {name}! Happy coding!")
                break
            print("HelpBot:", get_reply(message))
    except (EOFError, KeyboardInterrupt):
        # Input ended (Ctrl+D / Ctrl+C): close politely instead of crashing.
        print("\nHelpBot: Chat ended. Goodbye!")


if __name__ == "__main__":
    main()
