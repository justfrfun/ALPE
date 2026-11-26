# Interface Contracts

> **Working Interface Specification**
>
> This document defines the standardized interfaces between the major architectural components of the Argument-Level Policy Enforcement (ALPE) Layer. These contracts establish stable communication boundaries while remaining independent of the AI orchestration framework, business domain, policy engine implementation, and downstream tool implementations.

---

# 1. Standardized Tool Invocation

## Purpose

The Standardized Tool Invocation defines the interface between the Agent Orchestration Layer (AOL) and ALPE. It provides a normalized representation of a proposed tool invocation, allowing ALPE to operate independently of any specific AI framework or tool invocation format.

Different orchestration frameworks may represent tool invocations differently. Framework-specific adapters are responsible for translating native tool invocation formats into the standardized interface consumed by ALPE.

```
Agent Orchestration Layer
            │
            ▼
Standardized Tool Invocation
            │
            ▼
           ALPE
```

## Design Principles

- Framework independent
- Business-domain independent
- Tool implementation independent
- Extensible without breaking existing integrations

## Required Information

| Information | Description |
|-------------|-------------|
| Invocation ID | Unique identifier for the proposed tool invocation. |
| Tool Name | Name of the requested MCP tool. |
| Tool Arguments | Structured arguments supplied to the tool. |
| Timestamp | Time the invocation was generated. |
| Source | Metadata describing the originating orchestration framework or agent. |

## Optional Information

- Session identifier
- Conversation or thread identifier
- Agent identifier
- Additional orchestration metadata

Tool arguments describe the proposed operation. Agent-supplied arguments or metadata do not, by themselves, establish trusted resource facts for authorization.

---

# 2. Policy Request

## Purpose

The Policy Request defines the interface between ALPE and the Policy Decision Point (PDP). ALPE validates the incoming tool invocation, coordinates trusted authorization-context resolution, and constructs a standardized Policy Request for evaluation.

The Policy Request represents the canonical authorization request understood by every PDP implementation supported by ALPE.

```
Standardized Tool Invocation
            │
            ▼
           ALPE
            │
            ▼
      Policy Request
            │
            ▼
            PDP
```

## Design Principles

- Independent of policy engine implementation
- Stable across business domains
- Stable across AI orchestration frameworks
- Extensible through optional contextual metadata

## Required Information

| Information | Description |
|-------------|-------------|
| Request ID | Unique identifier for the authorization request. |
| Principal | Identity requesting the operation. |
| Action | Tool name and requested operation. |
| Arguments | Tool arguments to be evaluated. |
| Timestamp | Time of authorization request generation. |

## Optional Information

- Resource information
- User roles
- Identity attributes
- Session context
- Runtime metadata
- Purpose or justification
- Environmental attributes
- Domain-specific metadata

## MVP Principal Interpretation

For the reference demonstration, the required Principal represents the customer on whose behalf the AI support agent acts. The agent remains represented by Source or optional agent metadata. The customer principal is supplied from trusted local application context without introducing an enterprise identity provider.

This interpretation does not make the core Policy Request customer-support-specific; another domain may use a different kind of principal while preserving the same required field.

## Context Resolution and Trust

ALPE coordinates trusted context resolution through a domain-neutral context-resolution boundary while constructing the Policy Request. A domain-specific resolver may populate the existing Resource Information or Domain-Specific Metadata context without changing the required contract fields.

For refund authorization in the reference demonstration, the customer-support resolver uses authoritative local data to supply order existence, ownership by the customer principal, and refund eligibility. The agent-provided order identifier is only a lookup key, and agent-supplied claims shall not be promoted to trusted authorization context. Core ALPE behavior remains independent of the resolver's domain semantics.

---

# 3. Policy Decision

## Purpose

The Policy Decision defines the interface between the PDP and ALPE. It communicates the authorization result and supporting information required for ALPE to enforce the decision and generate an audit record.

```
            PDP
            │
            ▼
     Policy Decision
            │
            ▼
           ALPE
```

## Design Principles

- Policy engine independent
- Human interpretable
- Machine actionable
- Extensible with additional decision metadata

## Required Information

| Information | Description |
|-------------|-------------|
| Decision ID | Unique identifier for the authorization decision. |
| Decision | Allow or Deny. |
| Reason Code | Machine-readable decision reason. |
| Explanation | Human-readable explanation of the decision. |
| Policy Identifier | Policy or rule responsible for the decision. |

## Optional Information

- Decision timestamp
- Policy version
- Obligations
- Recommendations
- Risk score
- Additional metadata

## Enforcement Binding

ALPE associates each returned Policy Decision with the exact Policy Request it submitted. Only an explicit allow decision for that request permits ALPE to forward the invocation to the MCP Server. The forwarded tool name and arguments must be the same operation evaluated by the PDP.

ALPE owns enforcement and forwarding; the MCP Server owns tool execution. Invalid or denied invocations are not forwarded. A downstream defense-in-depth rejection after an allow decision is an execution failure and remains distinct from the PDP decision.

---

# 4. Cross-Contract Audit Correlation

Audit correlation spans the three standardized interfaces but does not define a fourth standardized interface or add a new required field to them. ALPE assigns a unique audit correlation identifier when it receives a protected invocation attempt and before validation.

For a valid invocation that receives a Policy Decision, the audit chain correlates the Invocation ID, Request ID, Decision ID, and execution outcome. Any lifecycle stage not reached is recorded explicitly rather than represented by a fabricated artifact. If validation fails before a Policy Request exists, the audit record preserves the available received invocation data and any usable submitted Invocation ID, records a machine-readable validation failure code and human-readable explanation, explicitly states that no Policy Request was created and no Policy Decision was requested, and records that execution was not attempted.

---

# Future Evolution

Future versions of these contracts may introduce additional standardized context, including identity-aware attributes, runtime context, environmental information, delegated agent identity, and risk-based authorization metadata. Such additions should preserve backward compatibility while maintaining the stable interfaces defined by this specification.
