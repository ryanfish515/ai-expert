# Python and pip

Python is the main language for AI work. A script is a text file of Python code that the interpreter runs top to bottom. pip installs libraries other people wrote.

## Key ideas

| Term | Meaning |
|---|---|
| Interpreter | The program (`python`) that reads and runs Python code |
| Script | A `.py` file run from the terminal with `python file.py` |
| Library / package | Reusable code someone else wrote, installed with pip and loaded with `import` |
| pip | Python's package installer. It installs into whichever Python is active, which is why virtual environments matter. |

## Commands

| Command | What it does |
|---|---|
| `python file.py` | Run a Python script |
| `python -m module` | Run a module as a program, for example `python -m venv .venv` (`-m` for module) |
| `pip install name` | Install a library |
| `pip list` | List installed libraries |

## Related
- [virtual-environments.md](virtual-environments.md): where pip installs go
- [../../projects/sandbox/hello.py](../../projects/sandbox/hello.py): my first script
