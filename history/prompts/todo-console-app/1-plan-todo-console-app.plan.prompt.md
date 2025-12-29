---
id: 1
title: Plan Todo Console App
stage: plan
date: 2025-12-29
surface: agent
model: 
feature: todo-console-app
branch: 001-todo-console-app
user: 
command: /sp.plan
labels: ["plan","todo-app","console-app","python"]
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-console-app/plan.md
 - specs/001-todo-console-app/research.md
 - specs/001-todo-console-app/data-model.md
 - specs/001-todo-console-app/quickstart.md
 - specs/001-todo-console-app/contracts/cli-contract.md
tests:
 - 
---

## Prompt

```
---
description: Execute the implementation planning workflow using the plan template to generate design artifacts.
handoffs: 
  - label: Create Tasks
    agent: sp.tasks
    prompt: Break the plan into tasks
    send: true
  - label: Create Checklist
    agent: sp.checklist
    prompt: Create a checklist for the following domain...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.plan Create:
- High-level architecture sketch (modules, responsibilities, relationships)
- Project folder and file structure aligned with the specification
- Implementation phases for Phase I features
- CLI interaction flow mapping
- Error handling and validation approach

Decisions needing documentation:
- Task ID generation strategy (options and tradeoffs)
- In-memory data structure choice (list vs dict)
- Separation of concerns between CLI, service, and model layers
- Menu-driven vs command-based CLI interaction
- Handling of invalid input and edge cases

Testing strategy:
- Manual validation checks mapped directly to acceptance criteria
- Feature-by-feature verification steps
- Edge case validation (empty list, invalid ID, invalid input)
- Expected console output behavior for success and failure cases

Technical details:
- Follow spec-driven development strictly (no deviations from spec)
- No code generation at this stage
- Organize work by phases:
  - Foundation (project structure & core models)
  - Core Features (CRUD + completion toggle)
  - CLI Integration (menu & input/output)
  - Validation & Review
- Target environment: Python 3.13+, UV
- In-memory execution only
```

## Response snapshot

I have successfully completed the implementation planning for the Todo Console Application. The following artifacts have been created:

1. Implementation Plan (plan.md): Contains technical context, constitution check, project structure, and phase summaries.

2. Research Summary (research.md): Documents key decisions including:
   - Task ID generation strategy (auto-incrementing integers)
   - In-memory data structure choice (Python list)
   - Separation of concerns implementation (Model-Service-CLI)
   - CLI interaction approach (menu-driven interface)
   - Error handling strategy

3. Data Model (data-model.md): Defines the Task entity with attributes, validation rules, and state transitions.

4. Quickstart Guide (quickstart.md): Provides instructions for running and using the application.

5. CLI Contract (contracts/cli-contract.md): Specifies user actions and expected behaviors.

6. Agent Context Update: Updated the Qwen Code context file with the new technology information.

The plan follows the Model-Service-CLI architecture with clear separation of concerns as required by the constitution. All required features (Add, View, Update, Delete, Mark Complete/Incomplete) are covered in the design.

## Outcome

- ✅ Impact: Created complete implementation plan with all required artifacts
- 🧪 Tests: No tests required for this planning task
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, contracts/cli-contract.md
- 🔁 Next prompts: Ready for task breakdown with /sp.tasks
- 🧠 Reflection: The plan fully addresses all requirements and constraints

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin task breakdown with /sp.tasks