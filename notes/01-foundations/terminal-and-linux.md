# Terminal and Linux

I work in WSL (Ubuntu), which runs real Linux inside Windows. The shell is bash.

## Navigation and files

| Command | What it does |
|---|---|
| `pwd` | Show current folder |
| `ls` | List files |
| `cd folder` | Move into a folder (`cd ..` goes up, `cd ~` goes home) |
| `mkdir folder` | Create a folder |
| `mkdir -p path` | Create a folder and any missing parent folders in one go (`-p` is for parents) |
| `cat file` | Print a file's contents |
| `diff file1 file2` | Compare two files line by line. No output means they are identical. |
| `.` and `..` | Not commands: `.` means the current folder, `..` means the parent folder. Names starting with a dot are hidden. |

## Flags

A flag is an option added to a command to change how it behaves.

| Flag | What it does |
|---|---|
| `-r` | Reuse the current window (`code -r .`) |
| `-m` | Run a Python module as a program (`python -m venv .venv`) |
| `-m` (git) | Attach a commit message (`git commit -m "message"`). Same letter, different meaning per command. |
| `-a` | Include hidden files (`ls -a`) |
| `--version` | Print the installed version (`python --version`) |
