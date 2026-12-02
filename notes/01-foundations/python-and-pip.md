# Python and pip

Python is the main language for AI work. A script is a text file of Python code that the interpreter runs top to bottom. pip installs libraries other people wrote. This file also covers the language basics I've used so far.

## Key ideas

| Term | Meaning |
|---|---|
| Interpreter | The program (`python`) that reads and runs Python code |
| Script | A `.py` file run from the terminal with `python file.py` |
| Library / package | Reusable code someone else wrote, installed with pip and loaded with `import` |
| pip | Python's package installer. It installs into whichever Python is active, which is why virtual environments matter. |
| `$` vs. `>>>` prompt | `$` is the bash shell: it takes terminal commands. `>>>` is the interactive Python interpreter: it takes Python code. Typing one kind into the other fails. |
| Module vs. function | A module is a file of code (`time`). A function is something inside it that does one job (`time.time()`). `import time` loads the module; the dot reaches inside it. |
| Traceback | Python's error report. Read it from the **last line** up: the last line says what went wrong, the lines above say where. |
| `while` loop | Repeats its block as long as its condition is true. Something inside the loop has to change the condition, or it never stops. |

## Commands

| Command | What it does |
|---|---|
| `python file.py` | Run a Python script |
| `python` | Open the interactive interpreter (`>>>`). `exit()` or Ctrl+D leaves it. |
| `python -m module` | Run a module as a program, for example `python -m venv .venv` (`-m` for module) |
| `pip install name` | Install a library |
| `pip list` | List installed libraries |
| `help(name)` | Show the built-in documentation for a module or function, like `help(round)` |
| `input("prompt")` | Show a prompt, wait for Enter, and return what was typed as a string |
| `time.time()` | Current time in seconds. Two readings subtracted give how long something took. |
| `time.sleep(n)` | Pause for `n` seconds |
| `str(x)` | Turn a number into a string, so it can be joined to text with `+` |
| `round(x, n)` | Round to `n` decimal places. With no `n`, round to a whole number. |
| `len(s)` | Number of items, such as the characters in a string |
| `/` vs. `//` | `/` always gives a decimal (`7 / 2` is `3.5`). `//` divides and drops the remainder (`7 // 2` is `3`). |

## Examples

Timing something, from my typing test:

```python
import time

start = time.time()
typed = input("Type here: ")
elapsed = time.time() - start
print("Time: " + str(round(elapsed, 3)) + " s")
```

## Gotchas
- Don't name a script after a module, like `random.py`. `import random` then loads my file instead of the real module. (`time.py` happens to be safe because `time` is built into the interpreter, but it's a bad habit, so I renamed mine.)
- `"Time: " + 3.2` fails with a `TypeError`: text and numbers can't be joined with `+`. Wrap the number in `str()`.

## Check yourself
- What's the difference between `time` and `time.time()`?
- My typing test uses `len(sentence) // 5` for the number of words. Why `//` and not `/`?
- A traceback is 10 lines long. Which line do I read first, and why?
- In the typing test, why does the timer need to restart inside the `while` loop?

## Related
- [virtual-environments.md](virtual-environments.md): where pip installs go
- [../../projects/sandbox/hello.py](../../projects/sandbox/hello.py): my first script
- [typing-test-simple](../../projects/01-foundations/typing-test-simple/): first hand-written project, uses everything above
