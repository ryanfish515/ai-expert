# Session Log

Newest session at the bottom. For reference material by topic, see the other notes in this folder.

## 2026-11-29

**Goal:** build a working development environment and put organized study notes in a Git repository on GitHub.

### Environment
- Confirmed the WSL (Ubuntu) shell, bash, Python 3.10, pip, and Git. Used `apt`, the system package manager, to install the missing packages.
- Worked with the working directory, the home directory (`~`), the parent directory (`..`), and hidden files (names starting with a dot).

### Python
- Wrote `hello.py` and ran it through the Python interpreter from the terminal.
- Created and activated a virtual environment (`.venv`) to isolate project dependencies. Installed a package with `pip` and confirmed the active interpreter with `which python`.

### Git and GitHub
- Set the global Git identity and initialized a repository with `git init`, which creates the hidden `.git` directory.
- Wrote a `.gitignore`, staged files with `git add`, and saved the first commit.
- Files are tracked (in a commit), untracked (new to Git), or ignored (excluded by `.gitignore`). Checked each with `git ls-files` and `git status --ignored`.
- Created an empty GitHub repository, linked it as `origin` with `git remote add`, and pushed the `master` branch. Kept the name `master` rather than renaming to `main`.
- Core concepts: a commit is a snapshot, not a save. The staging area chooses what goes into the next commit. A branch is a movable label pointing at a commit. `origin` is the nickname of a remote, not a branch. `git status` compares the working directory against the last commit.

### Repository structure
- Organized the repository into `notes/` and `projects/`, with a README in each. Git tracks files, not folders, so a folder only appears once a file is inside it.
- Staged the deletion of a duplicate `hello.py` so Git's record matched the working directory.
- Notes are organized by topic, one file per subject, so new material gets added to the right file later. This log keeps the by-date record. A topic becomes its own folder only when it outgrows one file.

### Moving files from Windows into WSL
- The terminal has no file clipboard, so files are copied and moved with commands: `cp` copies, `mv` moves.
- WSL sees the Windows C: drive under `/mnt/c`, so `C:\Users\name\Documents` becomes `/mnt/c/Users/name/Documents`. A path starting with `/` is absolute and works from anywhere.
- Used `unzip -l` to list a zip and `unzip -d` to extract it. Moved files up a level with `mv files/* .` (the `*` wildcard matches every filename) and removed the empty folder with `rmdir`.

### Decisions and next steps
- Keep Git manual: stage, commit, and push by hand to learn how each step works.
- Next: set up Claude Code in WSL so Claude can edit notes directly in the repository. Review its changes with Git before committing. Then continue Module 1 with Python basics.