# Git and GitHub

Git records snapshots of a project over time so I can see what changed, when, and why, and go back if needed. GitHub hosts a copy of a Git repository online.

## Key ideas

| Term | Meaning |
|---|---|
| Repository | The project folder plus its full commit history, stored in the hidden `.git` folder |
| Commit | A permanent snapshot of the project at one moment, with a message, author and time. Closer to a version than a save: old commits are never overwritten. |
| Working directory | The actual files in the project folder. Changes here are not recorded until they are staged and committed. |
| Staging area | Where I choose which changes go into the next commit. `git add` fills it. |
| Tracked / untracked / ignored | Tracked: Git has it in a commit. Untracked: new, and Git isn't recording it yet. Ignored: excluded by `.gitignore`. |
| `.gitignore` | A file listing what Git should not track, such as `.venv/` |
| "working tree clean" | A `git status` message meaning every tracked file matches the last commit |
| Branch | A movable label pointing at a commit. Each new commit moves the current branch's label forward. |
| Branching | Starting a new branch from an existing commit. New commits move only the new branch's label, and I can switch back to the original. |
| Local / remote | Local is the repository on my machine. A remote is a copy hosted elsewhere, such as GitHub. |
| `origin` | The conventional nickname for the main remote. It is not a branch. `origin/master` means the remote's copy of `master`. |
| Push | Upload local commits to a remote |
| Rename detection | Git doesn't store renames. When a deleted file and a new file have the same contents, it works out that the file was renamed. After a plain `mv`, `git status` shows a deletion plus an untracked file until I stage both; then it shows `renamed`. `git mv` is a shortcut that moves and stages in one step. |

## Commands

| Command | What it does |
|---|---|
| `git config --global user.name "Name"` | Set the name attached to my commits (once per machine) |
| `git config --global user.email "email"` | Set the email attached to my commits (once per machine) |
| `git init` | Turn the current folder into a Git repository |
| `git status` | Show which files are new, changed or staged |
| `git status --ignored` | Same, plus files being ignored because of `.gitignore` |
| `git diff` | Show the exact line changes that are not staged yet (`--staged` shows the staged ones) |
| `git add .` | Stage all changes |
| `git commit -m "message"` | Commit the staged changes with a message |
| `git commit` | Without `-m`, opens nano to write the message |
| `git mv old new` | Move or rename a file and stage it as a rename |
| `git ls-files` | List every file Git is tracking |
| `git log --oneline` | Commit history, one line per commit, newest first |
| `git log --follow file` | History of one file, including from before it was renamed |
| `git remote add origin URL` | Link the local repository to a remote |
| `git remote -v` | List remotes and their URLs (`-v` for verbose) |
| `git branch` | List branches. The current one is marked with `*`. |
| `git branch -M main` | Rename the current branch to `main`. Only changes the label, not files. |
| `git push -u origin master` | Upload `master` to `origin`. `-u` links the branches so later a plain `git push` works. |

## Examples

The everyday loop:

```bash
git status            # what changed?
git diff              # exactly which lines?
git add .             # stage it
git commit -m "Describe why, not just what"
git push
```

Branching: circles are commits, arrows point forward in time. `nice_feature` branches off the main line and is merged back into `master`. `very_nice_feature` branches off `nice_feature` and has not been merged.

![Git branching diagram: circles are commits, labels are branches, time runs left to right](git-branching.png)

## Gotchas
- Git tracks files, not folders. An empty folder won't show up until a file is inside it.
- Deleting or moving a file in the folder doesn't update Git's record until the change is staged. `git status` shows where the folder and the record disagree.
- To finish a commit message in nano: Ctrl+X, then Y, then Enter.
- `git status` only lists differences, so committed and unchanged files don't appear in it.
- I kept the branch name `master` rather than renaming it to `main`. Both work; `main` is the newer default on GitHub.

## Check yourself
- What is the difference between the working directory, the staging area and a commit?
- I edit a file and run `git commit -m "fix"`, but nothing is committed. Why?
- Is `origin` a branch? What does `origin/master` refer to?
- I moved a tracked file with plain `mv`, and `git status` shows it deleted plus a new untracked file. What do I run so Git shows it as renamed, and why does that work?

## Related
- [terminal-and-linux.md](terminal-and-linux.md): `mv` and paths
- [claude-code.md](claude-code.md): reviewing Claude's edits with `git diff` before committing
