# Ziridium — design workspace

Ziridium is an inline Zero Trust MCP security broker for the unmodified Sentinel Sandbox. Current phase: **DESIGN_ONLY**. No broker implementation or official benchmark result is present.

## External planning skill

The reusable [objective-to-architecture V3 package](https://github.com/shanmukhdatta/dattu-skills/tree/4aec94828c0a9a99eb849e185317007f067f5824/skills/objective-to-architecture) is maintained in [Dattu Skills](https://github.com/shanmukhdatta/dattu-skills). This project does not track the reusable skill. Its own requirements, planning configuration, domain profile, objectives and evidence remain here.

**Prerequisites:** Git, Python 3.10+, macOS/Linux or compatible POSIX environment, an agent harness with filesystem and terminal access, native independent subagents and primary-source access for independent approval, the original organizer PDF and Sentinel v1.1 archive.

### 1. Install the pinned skill

Clone the catalog separately (skip if already cloned):

```sh
git clone https://github.com/shanmukhdatta/dattu-skills.git "$HOME/dattu-skills"
```

From the Ziridium project root, extract the pinned version without changing the catalog checkout. Do not overwrite an existing installation:

```sh
git -C "$HOME/dattu-skills" fetch origin
mkdir -p .agents/skills
if test ! -e .agents/skills/objective-to-architecture; then
  git -C "$HOME/dattu-skills" archive 4aec94828c0a9a99eb849e185317007f067f5824 skills/objective-to-architecture |
    tar -xf - -C .agents/skills --strip-components=1
else
  echo "Skill already installed; verify its revision before running."
fi
```

The installed copy is Git-ignored. Alternatively install the same version in your harness's supported global skill directory and adjust the paths below. Record the installed revision in preflight. Never commit a duplicate of the skill or overwrite an existing installation without review.

### 2. Restore official inputs

Follow [source setup](sources/README.md) and [Sandbox setup](sandbox/README.md). Original files are deliberately local-only. Verify originals and extracted source; unavailable mandatory evidence is a blocker.

### 3. Validate and run

From the project root after local installation:

```sh
SKILL=.agents/skills/objective-to-architecture
python3 "$SKILL/scripts/planning_checkpoint.py" --root . recover
python3 "$SKILL/scripts/planning_validator.py" --root .
python3 -m unittest discover -s "$SKILL/scripts" -p 'test_planning.py' -v
```

Open the project in Codex or Antigravity. Invoke `$objective-to-architecture` when supported, or explicitly reference the installed SKILL.md. Follow [START_PLANNING.md](START_PLANNING.md). For canonical publication use the installed helper with `--root . publish --stage STAGE_DIR`. The old project-root script wrappers have been removed; the generic Python tools travel with the skill.

Run a short native regression pilot before leaving the workflow unattended. Inspect PROGRESS.md, research/ and decisions/; resume from the last valid checkpoint.

## Project documents

| Need | Document |
|---|---|
| Idea and scope | [idea.md](idea.md), [WHAT_TO_BUILD.md](WHAT_TO_BUILD.md) |
| Project rules | [AGENTS.md](AGENTS.md) |
| Official requirements | [PROBLEM_STATEMENT.md](PROBLEM_STATEMENT.md) |
| Objectives | [OBJECTIVES.md](OBJECTIVES.md) |
| Configuration | [PLANNING_CONFIG.json](PLANNING_CONFIG.json), [domain profile](docs/planning/DOMAIN_PROFILE.md) |
| State and blockers | [PROGRESS.md](PROGRESS.md) |
| Accepted design and architecture | [PLAN.md](PLAN.md), [ARCHITECTURE.md](ARCHITECTURE.md) |
| Terminology | [GLOSSARY.md](GLOSSARY.md) |
| Evidence and decisions | [research/](research/), [decisions/](decisions/) |
| Skill instructions and templates | [external package](https://github.com/shanmukhdatta/dattu-skills/tree/4aec94828c0a9a99eb849e185317007f067f5824/skills/objective-to-architecture) |
| Historical audits | [original audit](research/WORKFLOW_AUDIT.md), [style refactor](research/SKILL_STYLE_REFACTOR.md), [V3 regression report](research/PORTABLE_SKILL_VALIDATION.md) |

The first three designs remain user-selected seeds awaiting independent review; OBJ-04 is a candidate. All 22 objective IDs and existing blockers remain intact. Historical audit paths and commands refer to the layout at the time of those audits; use the current external-skill commands above.

## After design approval

Review the design, public test seams and unresolved decisions. Authorize implementation separately. Inspect installed Matt Pocock skills and tracker; use dependency-aware vertical slices, a reviewed tracer bullet, TDD and actual Sentinel evaluation. See [issues/](issues/).

The V3 package passed 40 structural regression tests in its original development. Native V3 multi-agent regression remains necessary. Structural checks do not prove source truth, independence or security, and the skill is not a deterministic scheduler.
