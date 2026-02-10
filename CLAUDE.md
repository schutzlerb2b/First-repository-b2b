# CLAUDE.md

This file provides guidance to AI assistants (including Claude) working in this repository.

## Repository Overview

**First-repository-b2b** is a starter repository for a B2B project. It is currently in its initial stage with no application code, build system, or dependencies configured yet.

- **License:** Unlicense (public domain)
- **Primary branch:** `main`

## Repository Structure

```
.
├── CLAUDE.md        # AI assistant guidance (this file)
├── LICENSE          # Unlicense (public domain)
└── README.md        # Project introduction
```

## Current State

This is a freshly initialized repository. No programming language, framework, or tooling has been chosen yet. As the project evolves, this file should be updated to reflect:

- The chosen language and framework
- Build, test, and lint commands
- Project architecture and directory layout
- Coding conventions and style guidelines
- CI/CD pipeline details

## Development Guidelines

### Git Workflow

- The default branch is `main`.
- Use feature branches for new work.
- Write clear, descriptive commit messages that explain *why* a change was made.

### Adding New Tooling

When adding a build system, test framework, or linter, update this file with:

1. **Build command** (e.g., `npm run build`, `make`, `cargo build`)
2. **Test command** (e.g., `npm test`, `pytest`, `go test ./...`)
3. **Lint command** (e.g., `npm run lint`, `ruff check .`)
4. **Any required environment setup** (e.g., Node version, Python venv, environment variables)

### Code Style

No code style conventions have been established yet. When they are, document them here.

## For AI Assistants

- Read relevant files before making changes.
- Keep changes minimal and focused on the task at hand.
- Do not add unnecessary abstractions, comments, or features beyond what is requested.
- When this repository gains application code, prefer editing existing files over creating new ones.
- Update this CLAUDE.md file when significant tooling or architectural decisions are made.
