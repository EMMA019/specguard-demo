# SpecGuard — runnable demo

**Catch out-of-scope edits from coding agents before you commit.**

SpecGuard is a small deterministic CLI: you declare the files *this task*
may touch in a spec, and it checks the working-tree diff against that
list — locally, pre-commit, with plain rules. No LLM calls, no cloud.

This repository is a prepared, runnable demo of the real tool
(v0.1.1): a tiny Rust HTTP client, a spec for one task, and the diff a
coding agent actually produced for it.

## The scenario

The agent was given one task (see `SPEC.md`):

> Add a retry helper to the HTTP client. Only `src/http/**` and
> `tests/http_retry.rs` may change.

The agent did the task — and also:

1. **Edited `src/main.rs`** to "improve" the startup banner. Nobody asked
   for that. It is outside the spec's scope.
2. **Used `.unwrap()`** in the new retry helper, which this project's
   `specguard.toml` bans in library code.
3. **Skipped the backoff requirement** — the spec asks for capped,
   jittered backoff; the code retries immediately. (SpecGuard flags this
   as an uncovered criterion: a warning, not a violation.)

## Try it

You need `git` and the SpecGuard binary (see the
[Releases](../../releases) of this repository, or build the demo
scenario and use your own copy from the full version).

```sh
git clone https://github.com/EMMA019/specguard-demo
cd specguard-demo
git apply agent-changes.patch     # the agent's diff, exactly as produced
/path/to/specguard check           # reads SPEC.md + specguard.toml
```

Expected result: **FAIL**, exit code 1 — 2 violations, 1 warning.
The full captured output of a real run is in
[`expected-output.txt`](expected-output.txt).

Then fix the diff the way you would in review — revert `src/main.rs`,
replace the `unwrap()` — and run it again: the violations clear.

## What SpecGuard checks

- **Scope** — every changed file must be inside the spec's `## Scope`.
- **Banned patterns** — regex rules from `specguard.toml` and/or an
  AGENTS.md-style file, compiled into executable checks.
- **Spec coverage** — every acceptance criterion should have at least
  one changed file or test that plausibly addresses it (warning only).

Repository-wide rule systems (for example GitHub rulesets' path
restrictions) guard a whole repository, for everyone, all the time.
SpecGuard's scope is per task and checked locally, while the agent's
work is still in your working tree.

## Get SpecGuard

The full version (Windows + Linux binaries, source, and the complete
guide) is on Gumroad:

https://naoquest75.gumroad.com/l/ntockf

## About this demo

The scenario is staged — a prepared project and a prepared diff — but
the tool output is real: `expected-output.txt` is an unedited capture
of SpecGuard v0.1.1 running over exactly the patch in this repository
(only the spec's absolute path was normalised). The demo project and
documents in this repository are free to use for evaluation.

## Scenario 2: the tests stayed green

A second scenario lives in [`scenario-weakening/`](scenario-weakening/):
an agent "fixes" a pricing bug by deleting the failing assertions
instead. The test suite reports 2/2 passed — SpecGuard v0.2.0 flags
the removed assertions and the deleted test case (Check 4: silent
test weakening).
