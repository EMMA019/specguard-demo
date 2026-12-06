# AGENTS.md

Guidance for coding agents working in this repository.

## Banned patterns

- `eval\(` :: never use eval — it executes arbitrary strings
- `std::thread::sleep` :: no blocking sleeps in async code; use the timer API

## Style

- Prefer small, focused modules.
