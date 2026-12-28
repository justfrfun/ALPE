<!-- Sync Impact Report
- Version change: 1.0.2 -> 1.1.0
- Modified principles: None
- Modified sections: MVP Implementation Guardrails (technology constraints for the CS50 MVP: orchestration, web backend, tool execution boundary)
- Added sections: None
- Removed sections: None
- Rationale: one-week CS50 delivery; course-aligned stack (Python, SQLite, Flask); Principle VI (constrained, understandable MVP)
- Impact: Docs/00_Overview.md IC-AOL-1, IC-UI-1, IC-MCP-1; Docs/ALPE_Architecture.mmd; README.md. Principles I-V and all core ALPE contracts are unchanged.
- Follow-up TODOs: restoring LangGraph, FastAPI and the MCP SDK is a post-CS50 option behind the same interfaces. -->

<!--
Sync Impact Report
- Version change: 1.0.1 -> 1.0.2
- Modified principles:
  - IV. Reference-Domain Independence: clarified that domain-specific resolver semantics remain
    confined to the reference demonstration and outside core ALPE
  - V. End-to-End Traceability: clarified receipt-rooted audit correlation, explicit treatment
    of lifecycle stages not reached, and the prohibition on fabricated policy artifacts
- Added sections: None
- Removed sections: None
- Templates requiring updates:
  - ✅ updated: .specify/templates/plan-template.md
  - ✅ reviewed, no change: .specify/templates/spec-template.md
  - ✅ updated: .specify/templates/tasks-template.md
  - ✅ reviewed, no change: .specify/templates/constitution-template.md
  - ✅ reviewed, no change: installed Spec Kit command skills and README.md
- Authoritative documents and feature artifacts synchronized:
  - ✅ updated: Docs/00_Overview.md
  - ✅ updated: Docs/01_Reference_Demonstration.md
  - ✅ updated: Docs/02_Interface_Specification.md
  - ✅ updated: specs/001-alpe-mvp/spec.md
- Follow-up TODOs: None
-->
# ALPE Constitution

## Core Principles

### I. Pre-Execution Policy Gate (NON-NEGOTIABLE)
Every AI-generated invocation of a protected tool MUST be intercepted and evaluated before
execution. A valid invocation MUST receive a Policy Decision from the Policy Decision Point
(PDP) before execution; an invalid invocation MUST be rejected before execution. ALPE MUST
enforce the decision before the execution boundary. A denied invocation MUST NOT reach the
MCP Server, a tool implementation, a service or API, or any other downstream system. This is
ALPE's central guarantee.

### II. Logical Separation of Responsibilities
Agent orchestration, ALPE policy enforcement, PDP policy evaluation, tool execution, and
auditing MUST remain logically separate responsibilities behind explicit interfaces, even
when deployed in one application. Enterprise authorization decisions governing AI-generated
tool invocations MUST be evaluated by the PDP and enforced by ALPE, rather than being embedded
in agent orchestration or MCP tool implementations. Downstream services MAY retain their own independent
authentication, authorization, validation, and data-protection controls as defense in depth.
The PDP MUST NOT execute tools, and audit persistence MUST NOT make or enforce policy decisions.
This separation keeps each concern independently understandable, testable, and replaceable.

### III. Stable Interface Boundaries
The Standardized Tool Invocation, Policy Request, and Policy Decision interfaces MUST remain
stable architectural boundaries. Components MUST depend on these contracts rather than on
another component's internal implementation. Extensions SHOULD preserve backward compatibility.
Any breaking contract change MUST be explicitly approved, versioned, and synchronized across
the Interface Specification and every affected producer and consumer. A constitution amendment
is required only when the change alters a governing principle.

### IV. Reference-Domain Independence
Core ALPE enforcement, policy-evaluation mechanisms, auditing, and standardized contracts MUST
remain independent of the customer-support reference demonstration. Customer, order, refund,
and other domain-specific semantics MUST remain confined to demonstration policies, context
resolvers, tools, services, and data. Replacing the demonstration domain MUST NOT require changes
to core ALPE components.

### V. End-to-End Traceability
Every received protected invocation attempt MUST produce a reconstructable audit chain rooted
in a unique audit correlation identifier assigned by ALPE before validation. The chain MUST preserve
the available received invocation data, link every lifecycle artifact that exists, and
explicitly identify any stage not reached; Policy Request or Policy Decision artifacts MUST NOT
be fabricated. For valid invocations, every invocation, request, and decision identifier that
exists MUST remain correlated. Every outcome MUST state whether execution succeeded, failed, or
was not attempted, and why. The record MUST be readable independently of agent conversation
state.

### VI. Constrained, Understandable MVP
The MVP MUST remain minimal, local, modular, understandable, and suitable for a CS50 final
project. Each added dependency, abstraction, process, or component MUST directly support an
authoritative MVP requirement. Future-evolution capabilities MUST remain out of scope unless
the governing documents and this constitution are explicitly amended.

## MVP Implementation Guardrails

All explicit `IC-*` implementation constraints in `Docs/00_Overview.md` are binding as amended by this constitution; the source document controls if this summary omits detail. In particular:

- The MVP MUST be primarily Python, with core backend components in one application and repository. Agent orchestration MUST be a deterministic rule-based agent that accepts a natural-language request and emits Standardized Tool Invocations through the same interface a framework-based orchestrator would use.
- The PDP MUST use the in-application custom deterministic evaluator behind its replaceable interface. Audit records MUST use SQLite; JSON audit output remains optional.
- Tool execution MUST use local mock tools and local mock services behind a single execution-boundary function that ALPE alone may call. The UI MUST use a Flask backend with lightweight HTML, Bootstrap, and minimal JavaScript, run locally, and MUST NOT require a separately deployed frontend.

No plan or implementation may silently substitute technologies, add external production infrastructure, or relax these MVP constraints.

## Compliance Gates

Every feature specification and implementation plan MUST be checked against all principles
before implementation, and generated tasks MUST cover every applicable guardrail. Review MUST
verify the pre-execution gate, denied-path isolation, responsibility boundaries, contract
stability, audit correlation, reference-domain independence, and MVP implementation
constraints. A failed gate blocks implementation or demonstration until the artifact is
corrected or this constitution is amended.

## Governance

This constitution governs durable, project-wide engineering decisions. `Docs/00_Overview.md`,
`Docs/01_Reference_Demonstration.md`, and `Docs/02_Interface_Specification.md` remain
authoritative for detailed requirements and contracts; conflicts MUST be resolved in the
affected source documents and constitution before implementation proceeds.

Amendments MUST state their rationale and impact, update dependent templates and guidance,
prepend an updated Sync Impact Report, and record the approval date. Versions follow semantic
versioning: MAJOR for incompatible governance changes, MINOR for new or materially expanded
principles, and PATCH for non-semantic clarification. Constitution compliance MUST be reviewed
during specification, planning, task generation, and implementation review; exceptions require
an amendment rather than an undocumented waiver.

**Version**: 1.1.0 | **Ratified**: 2026-08-01 | **Last Amended**: 2026-12-27
