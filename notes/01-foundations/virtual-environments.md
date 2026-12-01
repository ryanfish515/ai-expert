# Virtual environments

A virtual environment is a separate copy of Python for one project, so each project keeps its own libraries and versions without conflicting with others.

## Key ideas

| Term | Meaning |
|---|---|
| Virtual environment (venv) | A folder (usually `.venv`) containing a Python interpreter and its own installed libraries |
| Activate | Point the current terminal at the venv's Python and pip. Only lasts for that terminal session. |
| `(.venv)` in the prompt | The sign that a venv is active |

## Commands

| Command | What it does |
|---|---|
| `python -m venv .venv` | Create a virtual environment in a hidden `.venv` folder |
| `source .venv/bin/activate` | Turn it on |
| `deactivate` | Turn it off |
| `which python` | Show which Python is running. Inside a venv the path ends in `.venv/bin/python`. |

## Gotchas
- Every new terminal starts with the venv off, so I have to activate it again.
- `.venv/` goes in `.gitignore`. It's large and can be recreated, so it doesn't belong in Git.

## Check yourself
- I run `pip install requests` and then my script says `requests` isn't found. What is the likely cause, and which command would confirm it?
- Two projects need different versions of the same library. How do virtual environments make that possible?

## Related
- [python-and-pip.md](python-and-pip.md)
- [git-and-github.md](git-and-github.md): `.gitignore`
