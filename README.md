# HelpBot - Helpdesk Chatbot with Error Guide

HelpBot is a console chatbot for a college helpdesk. It greets the student, cleans messy input, and explains common Python errors in plain English.

## Features

- Asks for the student's name and cleans it (`strip()`, `title()`).
- Cleans every message (`strip()`, `lower()`) so capital letters and extra spaces do not matter.
- Recognises five errors using keyword matching with the `in` operator: **SyntaxError, NameError, TypeError, IndentationError, ValueError**. It explains what each one means and how to fix it.
- Accepts either a **one-line error** (`NameError: name 'x' is not defined`) or a **whole pasted traceback** (several lines). A pasted traceback is read as one message, so the bot answers once.
- Accepts your **faulty code** too. Paste the code, then press **Enter on an empty line**; HelpBot runs it in a separate Python process (stopped after 5 seconds, with no keyboard input), reads the error Python reports, and explains it with the same keyword matching.
- Keeps chatting in a `while True` loop until the student types `bye`, `goodbye`, `exit` or `quit`.

## Requirements

- Python 3.8 or newer. No extra libraries are needed.

## How to run

1. Put `helpbot.py` and `test_helpbot.py` in the same folder.
2. Open a terminal in that folder.
3. Start the chatbot:
   ```
   python helpbot.py
   ```
   (On some systems use `python3 helpbot.py`.)
4. Type your name, then paste a Python error message, for example:
   ```
   NameError: name 'totl' is not defined
   ```
   or paste the whole traceback, starting from the line `Traceback (most recent call last):`. HelpBot keeps reading lines until it reaches the final error line (or a blank line), then answers once.

   or paste your **faulty code** (all lines), then press **Enter once on an empty line**. For example:
   ```
   total = 10
   print(totl)
   ```
   *(empty line)* HelpBot runs the code, sees the `NameError`, and explains it. Note that HelpBot really **runs** the code you paste, exactly as if you ran it yourself, so only paste your own code.
5. Type `bye` to quit.

### If the program does not accept input

HelpBot needs a place where you can type. It will not work in an **output-only panel**.

- **VS Code:** do not use the "Run Code" button of the Code Runner extension (its output panel is read-only). Use the normal "Run Python File" button, or open the Terminal and type `python helpbot.py`.
- **Windows:** open Command Prompt in the folder and use `python helpbot.py` or `py helpbot.py`.
- **IDLE:** open `helpbot.py` and press **F5**; type in the Python Shell window.
- **Online compilers:** many ask you to type all inputs in a box *before* running. Use a terminal or IDLE instead for a live chat.
- Make sure you use **Python 3** (check with `python --version`). Python 2 does not work.

If input is not available, HelpBot now says so and tells you to use a terminal, instead of closing silently.

## How to run the tests

```
python test_helpbot.py
```

It prints a table of 72 test cases and a final "passed" count.

## Project files

| File | Purpose |
|------|---------|
| `helpbot.py` | The chatbot program |
| `test_helpbot.py` | Automatic tests (typical, boundary, invalid inputs) |
| `error_gallery.md` | Five faulty snippets with messages, causes and fixes |
| `test_report.md` | Test results and how they were verified |
| `analytical_note.md` | Design choices, limitations and improvements |
| `README.md` | This file |

## Code structure

| Function | Job |
|----------|-----|
| `clean_name(raw)` | Formats the student's name |
| `clean_message(raw)` | Standardises a message for matching |
| `starts_traceback(message)` | Checks whether a first line begins a pasted traceback |
| `is_error_line(raw_line)` | Checks whether a line is the final error line of a traceback |
| `read_message(prompt)` | Reads one message, joining all lines of a pasted traceback |
| `is_goodbye(message)` | Checks whether the student wants to leave |
| `detect_error(message)` | Finds which error the message mentions |
| `explain_error(key)` | Builds the plain-English explanation |
| `looks_like_code(message)` | Checks whether a message is code instead of an error |
| `is_code_input(raw)` | Checks whether the first line of a message looks like code |
| `run_code(code)` | Runs pasted code in a separate Python process (5-second limit) |
| `check_code(code)` | Runs the code and explains the error Python reports |
| `get_reply(message)` | Chooses the bot's reply |
| `main()` | Runs the chat loop |

## Example

```
HelpBot: Hi! What is your name? rahul sharma
HelpBot: Nice to meet you, Rahul Sharma! Paste a Python error and I will explain it.
Rahul Sharma: Traceback (most recent call last):
  File "s3.py", line 2, in <module>
    print("I am " + age + " years old")
          ~~~~~~~~^~~~~
TypeError: can only concatenate str (not "int") to str
HelpBot: That looks like a TypeError.
  What it means: You used an operation on the wrong kind of data, ...
  How to fix it: Convert the values to the same type first, ...
Rahul Sharma: bye
HelpBot: Goodbye, Rahul Sharma! Happy coding!
```

## Known limits

HelpBot only knows five error types and works by keyword matching. See `analytical_note.md` for details.
