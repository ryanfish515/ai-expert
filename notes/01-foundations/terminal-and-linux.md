# Terminal and Linux

The terminal is a text interface to the computer: I type a command, and the shell runs it. I work in WSL (Ubuntu), which runs real Linux inside Windows, and my shell is bash.

## Key ideas

| Term | Meaning |
|---|---|
| Shell | The program that reads and runs commands. Mine is bash. |
| Working directory | The folder I'm currently in. Commands act on it unless given another path. |
| `~` | My home folder (`/home/ryguy`) |
| `.` and `..` | Not commands: `.` is the current folder, `..` is its parent |
| Hidden files | Names starting with a dot, like `.git` or `.venv`. `ls` skips them. |
| Absolute vs. relative path | A path starting with `/` is absolute and works from anywhere. Any other path is relative to the working directory. |
| Flag | An option that changes how a command behaves, like `-a` in `ls -a`. The same letter can mean different things in different commands. |
| Wildcard `*` | Matches any filename. `files/*` means everything inside `files`. |
| `/mnt/c` | Where WSL sees the Windows C: drive. `C:\Users\name\Documents` becomes `/mnt/c/Users/name/Documents`. |
| Package manager | Installs system software. Ubuntu's is `apt`. |

## Commands

| Command | What it does |
|---|---|
| `pwd` | Show the working directory |
| `ls` | List files (`-a` includes hidden files) |
| `cd folder` | Move into a folder (`cd ..` goes up, `cd ~` goes home) |
| `mkdir folder` | Create a folder (`-p` also creates any missing parent folders) |
| `cat file` | Print a file's contents |
| `diff file1 file2` | Compare two files line by line. No output means they are identical. |
| `cp source destination` | Copy a file |
| `mv source destination` | Move or rename a file |
| `rmdir folder` | Remove an empty folder |
| `unzip -l file.zip` | List what's inside a zip without extracting it |
| `unzip file.zip -d folder` | Extract a zip into a folder |
| `sudo apt install name` | Install system software |
| `code -r .` | Open the current folder in VS Code, reusing the current window (`-r`) |
| `name --version` | Print a program's installed version, for example `python --version` |

## Examples

Copy a file from Windows into the current folder, then move everything out of a subfolder and delete the empty folder:

```bash
cp /mnt/c/Users/name/Documents/notes.zip .
unzip notes.zip -d files
mv files/* .
rmdir files
```

## Gotchas
- The terminal has no file clipboard. Copying and moving files is done with `cp` and `mv`.
- `rmdir` only removes empty folders. That makes it a safe choice, because it refuses to delete anything still inside.
- `mv file name` moves the file *into* `name` if a folder by that name exists, and otherwise *renames* the file to `name`. I renamed my typing test to `01-foundations` by accident this way. When I mean a folder, I add a trailing slash (`mv file name/`): if the folder doesn't exist, `mv` errors instead of renaming.

## Check yourself
- I'm in `/home/ryguy/ai-expert/notes`. Where does `cd ..` take me, and where does `cd ~` take me?
- Why might `ls` show nothing in a folder that contains a `.git` folder?
- What is the Linux path for `C:\Users\ryan\Desktop`, and why does it start with `/`?

## Related
- [git-and-github.md](git-and-github.md): `git mv` is the Git-aware version of `mv`
