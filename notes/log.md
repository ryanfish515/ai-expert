# Session log

One short entry per session, newest at the bottom. The log points to notes and projects instead of repeating them. Template: [README.md](README.md#log-entry-template).

## 2026-11-29
- **Goal:** build a working development environment and put organized study notes in a Git repository on GitHub.
- **Learned:** terminal navigation, paths, and moving files in from Windows ([terminal-and-linux](01-foundations/terminal-and-linux.md)); running scripts and pip ([python-and-pip](01-foundations/python-and-pip.md)); virtual environments ([virtual-environments](01-foundations/virtual-environments.md)); commits, staging, remotes and pushing ([git-and-github](01-foundations/git-and-github.md)).
- **Built:** [hello.py](../projects/sandbox/hello.py), plus this repository's `notes/` and `projects/` structure, pushed to GitHub.
- **Decisions:** keep Git manual (stage, commit and push by hand) to learn each step. Keep the branch name `master`. One notes file per topic; a topic gets its own folder only when it outgrows one file.
- **Next:** set up Claude Code in WSL, then Python basics.

## 2026-11-30
- **Goal:** set up Claude Code and understand how its permissions work.
- **Learned:** permission prompts and modes, `CLAUDE.md` vs. auto-memory ([claude-code](01-foundations/claude-code.md)); `git mv` and reviewing changes with `git diff` ([git-and-github](01-foundations/git-and-github.md)).
- **Built:** no project. Wrote `CLAUDE.md`, then restructured the notes: a shared template, a [roadmap](ROADMAP.md), the log moved to `notes/`, and a [projects index](../projects/README.md).
- **Decisions:** notes follow the templates in [README.md](README.md). Projects happen throughout each phase, not only as a capstone at the end.
- **Still fuzzy:**
- **Next:** review this restructure with `git diff` and commit it. Then Python fluency, with a first small project.

## 2026-12-01
- **Goal:** set up a plan for researching my route, then start hand-coding Python.
- **Learned:** `input()`, module vs. function (`time` vs. `time.time()`), timing with two `time.time()` readings, `str()`, `round()`, `len()`, `/` vs. `//`, `if` and `while` loops, reading a traceback from its last line, and the shell `$` prompt vs. the Python `>>>` prompt. Notes not written yet; they go in [python-and-pip](01-foundations/python-and-pip.md).
- **Built:** a working typing test with time, WPM and retry on mistakes ([typing-test-simple.py](../projects/typing-test-simple.py)), written by hand. Also set up [Phase 0: Preliminary investigation](00-preliminary-investigation/README.md) for researching the field, skills and grad programs.
- **Decisions:** add Phase 0 for information gathering, with rules so planning never replaces building. Moved personal context into Claude Code's private files instead of this public repo. WPM uses the standard 5 characters per word. A retry restarts the timer.
- **Still fuzzy:** when to use `while True` with `break` vs. a condition; f-strings (seen, not used yet).
- **Next:** write today's Python notes in my own words. Move the typing test into `projects/typing-trainer/`, add its README, and list it in [projects/README.md](../projects/README.md). Retype the clean version by hand. Planning: start `grad-programs.md` in Phase 0.
