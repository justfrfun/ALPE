# ALPE Day 1 Package: Constitution Amendment and Codex Specs

## 1. Decisions (confirmed by the user)
1. Nonexistent order versus resolver failure. FR-046 says a refund for a nonexistent, differently owned or ineligible order is a PDP deny. FR-013 says a resolver that cannot resolve required context is a separate failure where the PDP is never called. So: the resolver successfully reports that the order does not exist, and the PDP denies with its own reason code (DENY_ORDER_NOT_FOUND, distinct from DENY_ORDER_NOT_OWNED). A resolver crash or database error is a CONTEXT_RESOLUTION_FAILURE and no Policy Request or Decision exists.
2. Denial precedence. Not found, then not owned, then not eligible, then amount over $500. A $2,000 refund on someone else's order is denied as not owned, not routed to a human for escalation.
3. Decision-to-request binding. The Policy Decision contract has no request reference, but FR-016 requires detecting a mismatched decision. Add an optional request_id to PolicyDecision that the PDP echoes. ALPE treats a decision whose request_id is present and different as mismatched. It also lets the mismatch failure path be tested.
4. Natural-language requests (FR-001, FR-002). A rule-based agent (agent_script.py) parses canned and simple free-text requests with keyword and regex rules, and emits one or more Standardized Tool Invocations. FR-020 (each invocation in a multi-step request evaluated independently) stays testable.

## 2. Constitution amendment: v1.0.2 to v1.1.0
Version bump: MINOR. No governing principle (I to VI) changes. The amendment replaces named technologies in the implementation guardrails, which the constitution says requires an explicit amendment, not a silent substitution.

2.1 Sync Impact Report (prepend to the top of the constitution):
<!-- Sync Impact Report
- Version change: 1.0.2 -> 1.1.0
- Modified principles: None
- Modified sections: MVP Implementation Guardrails (technology constraints for the CS50 MVP: orchestration, web backend, tool execution boundary)
- Added sections: None
- Removed sections: None
- Rationale: one-week CS50 delivery; course-aligned stack (Python, SQLite, Flask); Principle VI (constrained, understandable MVP)
- Impact: Docs/00_Overview.md IC-AOL-1, IC-UI-1, IC-MCP-1; Docs/ALPE_Architecture.mmd; README.md. Principles I-V and all core ALPE contracts are unchanged.
- Follow-up TODOs: restoring LangGraph, FastAPI and the MCP SDK is a post-CS50 option behind the same interfaces. -->

2.2 Replacement for the MVP Implementation Guardrails section:
## MVP Implementation Guardrails
All explicit IC-* implementation constraints in Docs/00_Overview.md are binding as amended by this constitution; the source document controls if this summary omits detail. In particular:
- The MVP MUST be primarily Python, with core backend components in one application and repository. Agent orchestration MUST be a deterministic rule-based agent that accepts a natural-language request and emits Standardized Tool Invocations through the same interface a framework-based orchestrator would use.
- The PDP MUST use the in-application custom deterministic evaluator behind its replaceable interface. Audit records MUST use SQLite; JSON audit output remains optional.
- Tool execution MUST use local mock tools and local mock services behind a single execution-boundary function that ALPE alone may call. The UI MUST use a Flask backend with lightweight HTML, Bootstrap, and minimal JavaScript, run locally, and MUST NOT require a separately deployed frontend.
No plan or implementation may silently substitute technologies, add external production infrastructure, or relax these MVP constraints.
Also update Last Amended to 2026-12-27 and Version to 1.1.0 in the footer.

2.3 Source documents to update (same commit):
- Docs/00_Overview.md, IC-AOL-1 (line ~306): replace LangGraph with: the MVP shall implement the Agent Orchestration Layer as a deterministic rule-based agent emitting Standardized Tool Invocations.
- Docs/00_Overview.md, IC-UI-1 (line ~508): replace FastAPI with Flask.
- Docs/00_Overview.md, IC-MCP-1 (line ~447): replace with: the MVP shall implement a local mock tool server as an in-process execution boundary function reachable only through ALPE.
- Docs/00_Overview.md lines ~95, ~115: remove FastAPI and LangGraph from the technology lists, or mark as post-CS50.
- Docs/ALPE_Architecture.mmd lines 12-13: change FastAPI to Flask; change the AOL label to rule-based agent.
- README.md: note the CS50 stack and link this amendment.
spec.md has no LangGraph or FastAPI text, but check that every place it says MCP Server still reads correctly for an in-process tool server. Commit the amendment and tag it, for example v0.2-cs50-scope.

## 3. contracts.py specification (for Codex)
Standard library only: frozen dataclasses, type hints, Python 3.12. These classes hold valid data only. Validation is ALPE's job: alpe.py receives a raw dict and builds a ToolInvocation only if it passes. Codex must not add validation logic, defaults that hide missing required fields, or business rules. Field names are snake_case. Timestamps are ISO 8601 UTC strings.

ToolInvocation (Standardized Tool Invocation): invocation_id str (required); tool_name str (required); tool_arguments dict[str, Any] (required); timestamp str (required); source dict[str, Any] (required: framework or agent metadata); session_id, conversation_id, agent_id: str or None (optional); metadata dict[str, Any] (optional, default empty).

Helper types: Principal(principal_id: str; principal_type: str, MVP value customer; attributes: dict, default empty). Action(tool_name: str; operation: str or None).

PolicyRequest: request_id str (required); principal Principal (required); action Action (required); arguments dict[str, Any] (required); timestamp str (required); resource dict[str, Any] or None (optional: trusted facts from the resolver); context dict[str, Any] (optional, default empty: domain-specific and runtime metadata). For refunds the resolver puts these keys in resource: order_id, exists (bool), owner_customer_id (str or None), refund_eligible (bool). Agent-supplied claims never go in resource.

PolicyDecision: decision_id str (required); decision str, allow or deny (required); reason_code str (required); explanation str (required); policy_id str (required); request_id str or None (optional echo for mismatch detection); decision_timestamp str or None; policy_version str or None; obligations list[str] default empty; metadata dict[str, Any] default empty.

Constants (proposed):
- PDP reason codes: ALLOW_LOOKUP, ALLOW_REFUND_WITHIN_LIMIT, DENY_ORDER_NOT_FOUND, DENY_ORDER_NOT_OWNED, DENY_ORDER_NOT_ELIGIBLE, DENY_AMOUNT_EXCEEDS_LIMIT (explanation must state human escalation is required).
- Validation failure codes: VALIDATION_MISSING_FIELD, VALIDATION_UNKNOWN_TOOL, VALIDATION_BAD_ARGUMENT.
- Other failure codes: CONTEXT_RESOLUTION_ERROR, PDP_EVALUATION_ERROR, PDP_DECISION_INVALID, PDP_DECISION_MISMATCHED, EXECUTION_ERROR.
- Audit outcomes (the six in FR-027): VALIDATION_FAILURE, CONTEXT_RESOLUTION_FAILURE, PDP_EVALUATION_FAILURE, POLICY_DENY, EXECUTION_SUCCESS, EXECUTION_FAILURE.

## 4. schema.sql specification (for Codex)
SQLite. Money is stored as integer cents to avoid float errors. Use CHECK constraints for the enumerations.
Domain tables (mock data):
- customers: customer_id TEXT primary key; name TEXT not null.
- orders: order_id TEXT primary key; customer_id TEXT not null referencing customers; status TEXT not null; total_cents INTEGER not null; refund_eligible INTEGER not null, 0 or 1; refund_state TEXT not null default none, one of none or refunded.
- refunds: refund_id INTEGER primary key autoincrement; order_id TEXT referencing orders; amount_cents INTEGER not null; created_at TEXT not null.
Audit table audit_records (one row per received invocation attempt): audit_id TEXT primary key (the correlation ID, assigned before validation); received_at TEXT not null; raw_invocation_json TEXT (whatever was received, preserved as-is); invocation_id, tool_name TEXT (NULL if unusable at receipt); request_id, decision_id TEXT (NULL unless the artifact exists, never fabricated); policy_request_json, policy_decision_json TEXT (NULL unless created); validation_stage, resolution_stage, policy_stage (each one of passed, failed, not_reached); execution_stage (one of succeeded, failed, not_attempted); outcome TEXT not null (CHECK in the six audit outcomes); failure_code, reason_code TEXT; explanation TEXT not null (human-readable, readable without the conversation, FR-031); execution_result_json TEXT (NULL unless execution occurred).
Add two CHECKs only: policy_request_json must be NULL when validation_stage is not passed, and execution_stage must be not_attempted unless policy_stage is passed. Enforce the rest in tests.
Seed data (proposed; sample IDs were not recovered from earlier notes): CUST-1001 Alice (the signed-in customer in the demo) with ORD-5001 delivered $2,500 eligible and ORD-5003 cancelled $80 not eligible; CUST-1002 Bob with ORD-5002 delivered $300 eligible. Workflow 2 is a $200 refund on ORD-5001, workflow 3 is $2,000 on ORD-5001, workflow 4 is $200 on Bob's ORD-5002.

## 5. Prompts for Codex
Give these one at a time. Each already includes the AI-use comment CS50 asks for. Review every line it produces before committing.
Prompt A (contracts.py): Write only contracts.py for a Python 3.12 project. Use the standard library only, with frozen dataclasses and type hints. Implement exactly the classes, fields, types and defaults in section 3 of the attached spec (ToolInvocation, Principal, Action, PolicyRequest, PolicyDecision) plus the string constants for reason codes, failure codes and audit outcomes. Do not add validation, methods with business logic, or extra fields. Put this comment at the top of the file: "# AI-assisted: generated with ChatGPT Codex, reviewed and modified by me."
Prompt B (schema.sql and db.py): Write only schema.sql and db.py. schema.sql must create exactly the tables in section 4 of the attached spec with the stated CHECK constraints. db.py must contain only get_connection(), init_db(), and seed_demo_data() using the seed data in the spec, using sqlite3 from the standard library. Do not write any function that inserts audit records, and do not implement resolver, PDP or pipeline logic. Put this comment at the top of each file: "# AI-assisted: generated with ChatGPT Codex, reviewed and modified by me."

## 6. Day 1 done when
- [x] The four decisions in section 1 are confirmed or changed.
- [ ] Constitution is at v1.1.0 and the source docs match; committed and tagged.
- [ ] contracts.py, schema.sql and db.py exist, and the user has read every line.
- [ ] A throwaway script creates the database and seeds it without errors.
- [ ] The AI-use log has an entry for each Codex-generated file.
Day 2 starts with resolver.py and pdp.py, which the user writes. Claude will write the function signatures and acceptance tests for them first, so the user can code against them.
