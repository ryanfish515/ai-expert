# Claude Code

Claude Code is an AI assistant that runs in the terminal and works directly in a project: it can read files, edit them and run commands. Permissions control how much it can do without asking first.

## Key ideas

| Term | Meaning |
|---|---|
| Permission prompt | Claude asks before using a tool, such as editing a file or running a command. I can allow once, allow always, or deny. |
| Permission mode | How much Claude may do without asking. Default asks before edits and commands. Plan mode only reads and proposes. |
| Read-only vs. state-changing | Reading files and `git status`, `diff` and `log` can't break anything. Edits, commits and pushes change things, so those stay under my control. |
| `CLAUDE.md` | Project instructions Claude reads at the start of every session. It lives in the repo and is committed like any other file, so in a public repo anyone can read it. |
| `~/.claude/CLAUDE.md` | My personal instructions, applied in every project. Outside any repo, so it stays private. Good for background and rules that aren't specific to one project. |
| Auto-memory | Notes Claude keeps about me across sessions. Stored outside the repo in `~/.claude/projects/`, so it isn't in Git. |
| Fresh session | Each session starts without memory of earlier conversations. Anything that should carry over has to be written in `CLAUDE.md`, memory or my notes. |

## Commands

| Command | What it does |
|---|---|
| `claude` | Start Claude Code. The current folder becomes the project it works in. |
| Shift+Tab | Cycle through permission modes |
| `/permissions` | View and change what Claude may do without asking |
| `/memory` | Open the memory files to view or edit them |
| `/init` | Generate a starter `CLAUDE.md` by scanning the project |
| `! command` | Run a shell command myself from the Claude prompt. The output lands in the conversation. |

## Gotchas
- Review Claude's edits with `git diff` before committing, just as I would a teammate's work.
- Rules I want followed every session go in `CLAUDE.md`. Saying them once in chat only lasts for that conversation.

## Check yourself
- Why is `git status` safe to allow without asking, while `git push` is not?
- Where should a rule like "never commit for me" live so every future session follows it, and why there?
- What's the difference between `CLAUDE.md` and auto-memory?
- I have three places to put context: the repo `CLAUDE.md`, `~/.claude/CLAUDE.md` and auto-memory. Where does a personal fact go that I don't want on GitHub, and why not the repo file?

## Related
- [git-and-github.md](git-and-github.md): `git diff` for reviewing changes
- [../../CLAUDE.md](../../CLAUDE.md): my instructions for Claude in this repo
