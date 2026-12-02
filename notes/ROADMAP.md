# Roadmap

Syllabus for learning AI engineering. Phases build on each other, but later phases can start before earlier ones are fully done. I build small projects as I learn each topic, not just at the end. Each phase ends with a larger capstone project in the projects folder. The plan is subject to change as I go.

Status key: [x] done, [~] in progress, [ ] not started

## Phase 0: Preliminary investigation
- [ ] The AI/ML field: roles and where it's heading, especially medical imaging
- [ ] Skills those roles ask for
- [ ] Graduate programs: what they expect and offer (OMSCS, UTK, others)
- [ ] **Project:** a revised roadmap based on what I found, with the open questions closed or decided

## Phase 1: Working foundations
- [x] Terminal basics
- [x] Virtual environments
- [x] Git and GitHub basics
- [x] Claude Code setup
- [~] Python fluency: functions, classes, files, errors, testing
- [ ] Reading documentation and debugging
- [ ] **Project:** a full-screen terminal typing speed trainer

## Phase 2: Computer science fundamentals
- [ ] Data structures and algorithms
- [ ] How operating systems, processes and the filesystem work
- [ ] Networking basics: HTTP, APIs, DNS
- [ ] SQL and databases
- [ ] **Project:** a command-line app that stores data in a database and pulls from a public API

## Phase 3: Math for machine learning
- [ ] Linear algebra: vectors, matrices, transformations
- [ ] Probability and statistics
- [ ] Calculus intuition: derivatives, gradients
- [ ] **Project:** gradient descent and basic matrix operations written from scratch with NumPy

## Phase 4: Classical machine learning
- [ ] Data handling with NumPy and pandas
- [ ] scikit-learn: regression, classification, clustering
- [ ] Evaluation: train/test splits, overfitting, metrics
- [ ] **Project:** a model on a real dataset, with a written evaluation of how well it works and where it fails

## Phase 5: Deep learning
- [ ] Neural network fundamentals, built from scratch once
- [ ] PyTorch: training loops, GPUs
- [ ] Convolutional networks and image data
- [ ] Transformers and how language models work
- [ ] Exporting and running trained models (ONNX)
- [ ] **Project:** an image model trained end to end, exported, and run outside the training code

## Phase 6: LLMs, agents and automation
- [ ] Using model APIs
- [ ] Prompting and structured outputs
- [ ] Tool use and agent loops
- [ ] Evaluating agents and LLM output
- [ ] MCP and connecting tools
- [ ] Workflow automation projects
- [ ] **Project:** an agent that completes a real task, with tests for how it behaves

## Phase 7: Engineering and deployment
- [ ] Packaging and dependency management
- [ ] Docker and containers
- [ ] Building and serving an API
- [ ] Testing and CI
- [ ] Cloud basics
- [ ] **Project:** deploy an earlier project so it runs somewhere other than my laptop

## Phase 8: Safety, security and ethics (runs alongside everything)
- [ ] AI threat models and misuse
- [ ] Prompt injection and agent security
- [ ] Model evaluation and red-teaming basics
- [ ] IP, data provenance and responsible deployment
- [ ] **Project:** attack my own Phase 6 agent (for example with prompt injection), document what broke, and fix it

## Portfolio
Near the end, pick the strongest two or three projects above and polish them: clear READMEs, tests, and a short write-up of what each one does and what I learned.

## How I use this file
- Each phase's notes go in a numbered folder in `notes/` (Phase 0 is `00-preliminary-investigation`, Phase 1 is `01-foundations`). Each session gets a short entry in `log.md` at the repo root.
- Projects happen throughout, not only at the end of a phase. When a concept clicks, I build something small that uses it. Each phase's **Project** line is its capstone.
- Every project gets its own folder with a README, inside its phase folder in `projects/` (like `projects/01-foundations/`),, and is listed in `projects/README.md`.
- When a topic is understood, not just read about, mark it [x] here. A good test: I've used it in a project and can answer its "Check yourself" questions.
