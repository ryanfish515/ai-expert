# Virtual Environments

A virtual environment is an isolated Python for one project, so each project keeps its own libraries.

| Command | What it does |
|---|---|
| `python -m venv .venv` | Create a virtual environment in a hidden `.venv` folder |
| `source .venv/bin/activate` | Turn it on; the prompt shows `(.venv)` |
| `deactivate` | Turn it off |
| `which python` | Show which Python is running; inside a venv the path ends in `.venv/bin/python` |
