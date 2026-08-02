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

---

# 2. Policy Request

## Purpose

The Policy Request defines the interface between ALPE and the Policy Decision Point (PDP). ALPE validates the incoming tool invocation, enriches it with any available authorization context, and constructs a standardized policy request for evaluation.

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

---

# Future Evolution

Future versions of these contracts may introduce additional standardized context, including identity-aware attributes, runtime context, environmental information, delegated agent identity, and risk-based authorization metadata. Such additions should preserve backward compatibility while maintaining the stable interfaces defined by this specification.