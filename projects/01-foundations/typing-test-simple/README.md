# Typing test (simple)

Shows a sentence, times how long it takes me to type it, and prints the time and words per minute. If I make a mistake, it waits 3 seconds and starts over.

- **Phase:** 1, Python fluency: `input()`, the `time` module, `while` loops, basic arithmetic
- **Run it:** from the repo root, no libraries needed:

  ```bash
  python projects/01-foundations/typing-test-simple/typing-test-simple.py
  ```

Design choices: a "word" is 5 characters (the standard WPM convention), and a retry restarts the timer.

## What I learned
- Timing something by taking two `time.time()` readings and subtracting them
- `while` keeps looping until the typed sentence matches exactly
- Notes: [python-and-pip.md](../../../notes/01-foundations/python-and-pip.md)

## What I'd do differently
- (to write)
