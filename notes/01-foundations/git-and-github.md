# Git and GitHub

## Commands

| Command | What it does |
|---|---|
| `git config --global user.name "Name"` | Set the name attached to your commits (once per machine) |
| `git config --global user.email "email"` | Set the email attached to your commits (once per machine) |
| `git init` | Turn the current folder into a Git repository |
| `git status` | Show which files are new, changed, or staged |
| `git add .` | Stage all changes, meaning mark them to be included in the next commit |
| `git commit -m "message"` | Save a snapshot of the staged changes with a description |
| `.gitignore` | A file listing what Git should not track, such as `.venv/` |
| `git commit` | Without `-m`, opens a text editor (nano) so you can write the commit message there |
| In nano: Ctrl+X, then Y, then Enter | Exit nano and save. Saving the message is what completes the commit. |
| "working tree clean" | A `git status` message meaning every tracked file matches the last commit. `status` only lists differences, so committed and unchanged files don't appear. |
| `git ls-files` | List every file Git is tracking |
| `git status --ignored` | Normal status, plus a list of files Git is ignoring because of `.gitignore` |
| `git remote add origin URL` | Link the local repository to a remote one on GitHub. `origin` is just the conventional nickname for that remote. |
| `git remote -v` | List the remotes this repository knows about and their URLs (`-v` is verbose) |
| `git branch` | List branches; the current one is marked with `*`. A branch is a named line of commit history. |
| `git branch -M main` | Rename the current branch to `main` (`-M` means move/rename, even if the name is taken). Only changes the label, not your files. |
| `git push -u origin master` | Upload the local `master` branch's commits to the remote named `origin`. `-u` links the two branches so later you can just run `git push`. |
| `git log --oneline` | Show commit history, one line per commit: a short ID and its message, newest first |

## Concepts

| Term | Meaning |
|---|---|
| Commit | A permanent snapshot of your project at one moment, with a message, author, and time. Closer to a version than a save: old commits are never overwritten. |
| Staging area | A holding area where you choose which changes go into the next commit (`git add` fills it). |
| Repository | The project folder plus its full commit history, stored in the hidden `.git` folder. |
| Branch | A movable label pointing at a commit. Each new commit moves the current branch's label forward. |
| Local / remote | Local is the repository on your machine; remote is a copy hosted elsewhere, such as GitHub. |
| Push | Upload your local commits to a remote. |
| Branching | Starting a new branch from an existing commit. New commits move only the new branch's label; the original branch is untouched and you can switch back to it. |
| `origin` | The nickname of a remote, not a branch. `origin/main` means the remote's copy of the `main` branch. |
| Working directory | The actual files in your project folder. Changes here (edits, deletions, moves) are not recorded by Git until you stage and commit them. `git ls-files` shows Git's record; `git status` shows where the folder and the record disagree. |

## Branching diagram

![Git branching diagram: circles are commits, labels are branches, time runs left to right](git-branching.png)

Reading the diagram: circles are commits and arrows point forward in time. `nice_feature` branches off the main line and is merged back into `master`. `very_nice_feature` branches off `nice_feature` and has not been merged.
