# Notes

Study guide for learning AI engineering. Notes are selective: core ideas, key commands, and the non-obvious tips. They are not a record of everything I did.

- [ROADMAP.md](ROADMAP.md): the syllabus and my progress through it
- [../log.md](../log.md): one short entry per session, kept at the repo root
- [../projects](../projects/README.md): what I've built. Notes explain; projects prove I understand.

## Phases

- [00-preliminary-investigation](00-preliminary-investigation/README.md): the field, relevant skills, graduate programs
- [01-foundations](01-foundations/README.md): terminal, Python, environments, git, Claude Code

## How these notes are organized

- One folder per roadmap phase, numbered to match: `01-foundations`, `02-cs-fundamentals`, and so on. Create a phase's folder when I start that phase, not before.
- One file per topic inside a phase folder. Add to an existing file before creating a new one. A topic gets its own folder only when it outgrows a single file.
- Each phase folder has a README listing its topic files.
- Every topic file uses the template below, and every log entry uses the log template.

## Topic file template

```markdown
# Topic name

One or two sentences: what this is and why it matters.

## Key ideas
| Term | Meaning |
|---|---|

## Commands
| Command | What it does |
|---|---|

## Examples
Code blocks, worked problems, or diagrams that a table can't show.

## Gotchas
- Non-obvious tips and mistakes I actually made.

## Check yourself
- Questions to answer from memory before rereading the note.

## Related
- Links to other notes and to projects that use this topic.
```

Rules:
- The summary and **Key ideas** are always present. The other sections appear only when they have content, but always in this order.
- **Commands** is for anything typed exactly: shell commands, Python syntax, keyboard shortcuts. Math topics can use it for formulas, or skip it.
- **Check yourself** questions should be answerable from the note without rereading it, and should test understanding ("why"), not just recall ("what").

## Investigation note template

Used in `00-preliminary-investigation/` instead of the topic template.

```markdown
# Title

## Question
The open question this note answers, and which decision it feeds.

## Findings
| Item | Detail | Source |
|---|---|---|

## Decision
What I decided, or "not yet, because...".

## Next action
One concrete step.
```

## Log entry template

```markdown
## YYYY-MM-DD
- **Goal:** what I set out to do
- **Learned:** topic, with a link to the note where it now lives
- **Built:** the project I worked on, with a link, or "nothing"
- **Decisions:** choices worth remembering (optional)
- **Still fuzzy:** what to review next time
- **Next:** where to pick up
```

The log points to notes rather than repeating them. If something is worth explaining, it goes in a topic file and the log links to it.
