---
id: 0002
title: Create Global Constitution
stage: constitution
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: n/a
command: /sp.constitution
labels: ["constitution", "setup", "governance", "phase-governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - N/A
---

## Prompt

Create a single global constitution for the entire "Evolution of Todo" project,
covering Phase I through Phase V.

This constitution must define:

1. Spec-Driven Development as mandatory
   - No agent may write code without approved specs and tasks
   - All work must strictly follow the order:
     Constitution → Specify → Plan → Tasks → Implement

2. Agent Behavior Rules
   - No manual coding by humans
   - No feature invention
   - No deviation from approved specifications
   - Refinement must occur at the specification level, never at the code level

3. Phase Governance
   - Each phase must be strictly scoped by its own specification
   - Features from future phases must never appear in earlier phases
   - Architecture may evolve only through updated specifications and plans

4. Technology Constraints
   - Python 3.13+ for backend
   - In-memory storage for Phase I
   - Next.js frontend only in later phases
   - FastAPI, SQLModel, Neon DB only in later phases
   - OpenAI Agents SDK, MCP, Docker, Kubernetes, Kafka, Dapr only in later phases

5. Quality Principles
   - Clean architecture
   - Clear separation of concerns
   - Deterministic behavior
   - Production-readiness mindset

This constitution must remain stable across all phases
and act as the supreme governing document for all agents.

## Response snapshot

Created the Evolution of Todo Constitution (v1.0.0) at `.specify/memory/constitution.md` with:

**Five Core Principles:**

1. **Spec-Driven Development (NON-NEGOTIABLE)** - Enforces immutable workflow: Constitution → Specify → Plan → Tasks → Implement. No agent may write code without approved specs and tasks.

2. **Agent Behavior Rules** - Strict behavioral constraints: no manual coding by humans, no feature invention, no deviation from specs, specification-level refinement only.

3. **Phase Governance** - Each phase strictly scoped by its own specification; no future phase features in earlier phases; architecture evolves only through updated specs and plans.

4. **Technology Constraints** - Tightly controlled per phase:
   - Phase I: Python 3.13+, in-memory only, standard library
   - Phase II: Next.js frontend
   - Phase III: FastAPI, SQLModel, Neon DB
   - Phase IV: OpenAI Agents SDK, MCP
   - Phase V: Docker, Kubernetes, Kafka, Dapr

5. **Quality Principles** - Clean architecture, clear separation of concerns, deterministic behavior, production-readiness mindset.

**Additional Sections:**
- Phase Boundaries (detailed breakdown of Phases I-V)
- Development Workflow (7-step mandated process with prohibited actions)
- Governance (amendment process, compliance review, enforcement)

**Version Information:**
- Version: 1.0.0 (Initial Global Constitution)
- Ratified: 2025-12-30
- Last Amended: 2025-12-30

## Outcome

- ✅ Impact: Established stable governance foundation for entire Evolution of Todo project (Phases I-V)
- 🧪 Tests: N/A (constitution definition phase)
- 📁 Files: Created `.specify/memory/constitution.md`
- 🔁 Next prompts: `/sp.specify` to create Phase I feature specification
- 🧠 Reflection: Global constitution successfully enforces Spec-Driven Development as supreme governing document. Technology constraints clearly map to phases, preventing premature complexity. Agent behavior rules are explicit and non-negotiable.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create Phase I feature specification using `/sp.specify` command
