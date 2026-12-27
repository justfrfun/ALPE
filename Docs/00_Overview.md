# Argument-Level Policy Enforcement (ALPE) Layer

> **Working Design Document**
>
> This document serves as the primary engineering design notebook for the ALPE project. It captures the problem definition, architecture, requirements, design decisions, and implementation scope before they are formalized into Spec Kit artifacts.


# 1. Executive Summary
**What problem exists?**

Large Language Model (LLM) agents are becoming increasingly capable of interacting with external systems through tools, APIs, and other external services. While these capabilities enable powerful automation, they also introduce governance challenges because the same agent responsible for deciding what action to perform is often trusted to determine whether that action should be allowed.

Existing AI frameworks provide security mechanisms for tool interception and middleware, while enterprise authorization systems provide mature policy evaluation capabilities. However, these capabilities are typically delivered as separate products, tightly coupled to specific frameworks, or operate at coarse-grained request boundaries rather than providing a framework-agnostic, argument-level policy enforcement layer specifically designed for AI tool invocations.

**What is the proposed solution?**

This project proposes an Argument-Level Policy Enforcement Layer (ALPE), a framework-agnostic middleware that intercepts AI-generated tool invocations before they are executed. Rather than coupling authorization logic to a specific orchestration framework or tool implementation, ALPE introduces a dedicated enforcement layer that submits requests for deterministic policy evaluation and enforces the resulting decisions before execution.

**Why does this approach matter?**

The prototype demonstrates how separating policy enforcement from agent reasoning creates a modular architecture that is easier to audit, extend, and integrate across different agent frameworks. The system normalizes tool invocations into a common representation, evaluates authorization policies, records audit events, and either permits or blocks downstream tool execution.

# 2. Problem Statement

Large Language Model (LLM) agents are rapidly evolving from conversational assistants into autonomous systems capable of interacting with external applications, databases, APIs, and enterprise services through standardized tool invocation. This evolution enables AI systems to perform increasingly complex real-world tasks, ranging from retrieving sensitive information to executing business operations on behalf of users.

As agents become more autonomous, the consequences of an incorrect or unauthorized tool invocation become increasingly significant. A single tool may be appropriate in one context but inappropriate in another depending on who initiated the request, the arguments supplied, the surrounding conversation, organizational policies, or regulatory requirements. For example, a customer support representative may be authorized to issue a $200 refund but not a $2,000 refund, even though both actions invoke the same underlying `refund_order` tool.

Current AI agent frameworks primarily focus on orchestration, reasoning, memory, and tool execution. While many frameworks provide mechanisms for registering tools or inserting middleware, authorization logic is often embedded directly within individual tools or tightly coupled to a specific orchestration framework. This makes governance difficult to standardize, audit, reuse, and maintain across different AI ecosystems.


# 3. Design Objectives

The proposed architecture is guided by the following design objectives. These objectives define the qualities the system should possess independent of any specific implementation, framework, or technology stack.

**Separation of Concerns**

Policy enforcement should be isolated from agent reasoning, tool execution, and downstream services. Each architectural component should have a clearly defined responsibility, reducing coupling and improving maintainability.

**Centralized Policy Enforcement**

All protected tool invocations should pass through a single enforcement layer responsible for enforcing authorization decisions returned by the Policy Decision Point (PDP). Authorization logic should not be duplicated throughout individual agents or tool implementations.

**Framework Agnosticism**

The policy enforcement architecture should remain independent of any specific AI orchestration framework or communication protocol. The same architectural concepts should be applicable regardless of how tool invocations are generated.

**Auditability**

Every received protected tool invocation attempt should produce a complete and traceable audit trail containing the available invocation and policy artifacts, supporting context, and execution outcome. Lifecycle stages not reached should be recorded explicitly without fabricating artifacts.

**Extensibility**

Major architectural components should be replaceable without requiring significant changes to the overall system. Future policy engines, orchestration frameworks, databases, and communication protocols should integrate with minimal architectural impact.

**Deterministic Policy Evaluation**

Authorization decisions should be predictable, repeatable, and independently testable. Given the same request and policy set, the system should always produce the same result.

**Simplicity**

The initial implementation should remain appropriately scoped for a CS50 final project while demonstrating an architecture capable of supporting more advanced enterprise features in the future.

# 4. Proposed Solution

**What is ALPE?**
To address the governance challenges described in the previous section, this project proposes an **Argument-Level Policy Enforcement (ALPE) Layer**: a framework-agnostic middleware architecture that separates policy enforcement from AI agent reasoning.

**Where does ALPE sit and what does it do?**
Rather than allowing an AI agent to invoke external tools directly, ALPE introduces an independent enforcement layer between the agent and downstream services. Every protected tool invocation is intercepted and validated before execution. A valid invocation is evaluated against authorization policies and either allowed or denied; an invalid invocation is rejected without reaching the requested tool.

In addition to enforcing authorization decisions, ALPE centralizes the auditing of protected tool invocations. ALPE is responsible for generating audit records that capture the received invocation attempt, every policy artifact that exists, and the reasoning behind the final outcome. This provides a complete and traceable record of every protected action while ensuring that denied tool invocations are never executed.


# 5. High-Level Architecture

The ALPE architecture integrates with an existing AI application and downstream business systems by introducing a dedicated policy enforcement layer between agent reasoning and protected tool execution. While ALPE is the primary architectural contribution of this project, the surrounding components provide the context necessary to demonstrate end-to-end policy enforcement. The following sections describe each component, its responsibilities, and its role within the overall authorization workflow.

---

### Web UI

**Purpose**

Provides the user-facing interface for interacting with the system.

**Responsibilities**

- Accept user requests.
- Display agent responses.
- Display applicable validation or policy results and tool execution results.

**Planned (MVP) Implementation**

- Flask web application.

---

### Agent Orchestration Layer

**Purpose**

Interprets user requests, reasons about the appropriate actions to perform, and determines when external tools should be invoked.

**Responsibilities**

- Interpret natural language requests.
- Plan multi-step workflows.
- Select appropriate tools.
- Generate standardized tool invocations.
- Submit protected invocations to ALPE without a direct MCP, tool, or downstream execution path.

**Current Implementation (MVP)**

- Deterministic rule-based agent emitting Standardized Tool Invocations.

**Future Evolution**

- Support additional orchestration frameworks without modifying ALPE.

---

### Argument-Level Policy Enforcement (ALPE) Layer

**Purpose**

Acts as the architectural boundary between AI reasoning and downstream tool execution.

**Responsibilities**
- Assign a unique audit correlation identifier when an invocation is received.
- Validate the standardized tool invocation.
- Coordinate trusted authorization-context resolution through a domain-neutral context-resolution boundary.
- Construct a standardized policy request.
- Submit standardized policy request to the Policy Decision Point (PDP).
- Enforce policy decision.
- Forward an allowed invocation to the MCP Server without changing the authorized tool name or arguments.
- Generate audit records for every received protected invocation attempt.

**Future Evolution**
- Support additional identity-aware attributes, runtime context, environmental information, and context-resolver implementations.


---

### Policy Decision Point (PDP)

**Purpose**

Evaluates policy requests and returns deterministic authorization decisions.

**Responsibilities**

- Evaluate authorization policies.
- Return allow or deny decisions.
- Provide supporting policy context.
- Never execute tools.

**Current Implementation (MVP)**

- Custom deterministic policy engine.

**Future Evolution**

- Open Policy Agent (OPA).
- Cedar.

### Audit Store

**Purpose**

Persists a complete record of every received protected invocation attempt for auditing and traceability.

**Responsibilities**

- Persist available received invocation data and validation failures.
- Persist standardized policy requests when created.
- Persist authorization decisions when returned.
- Persist execution outcomes.
- Record explicitly when policy or execution stages were not reached.
- Support later inspection and debugging.

**Current Implementation (MVP)**

- Required SQLite audit persistence.
- Optional JSON audit output for inspection and debugging.

**Future Evolution**

- PostgreSQL.
- Centralized logging and analytics platforms.

### MCP Server

For the CS50 MVP, references to the MCP Server identify the local in-process tool execution boundary; the protected tools are local mock Python functions. A real MCP server and protocol integration are deferred to post-CS50.

**Purpose**

Provides the controlled interface between ALPE and downstream tool execution.

**Responsibilities**

- Receive only tool invocations forwarded by ALPE after an allow decision.
- Dispatch the authorized tool name and arguments to local mock tool functions without changing them.
- Return execution results.
- Contain no authorization logic.

**Current Implementation (MVP)**

- Local mock tool server implemented as an in-process execution boundary function reachable only through ALPE.

**Future Evolution**

- Production MCP servers.
- Additional communication protocols if required.

---

### Services and APIs

**Purpose**

Represent the downstream business systems invoked by protected tools.

**Responsibilities**

- Perform domain-specific operations requested by tools.
- Return execution results to the MCP Server.
- Remain independent of agent reasoning and policy enforcement.

**Current Implementation (MVP)**

- Local mock services required by `lookup_customer` and `refund_order`.

**Future Evolution**

- Enterprise APIs.
- Third-party services.
- Internal business systems.

### Data Governance Layer

**Purpose**

Provides fine-grained controls over what data may be accessed or returned by downstream systems.

**Responsibilities**

- Apply field masking.
- Filter queries or results.
- Enforce row- or attribute-level access controls.

**Future Evolution**

- This component is outside the MVP and represents adjacent future scope.

### Customer Database

**Purpose**

Stores the customer and transaction data used by downstream services.

**Responsibilities**

- Persist customer records.
- Persist order or refund information.
- Support mock service operations.

**Current Implementation (MVP)**

- SQLite.

**Future Evolution**

- PostgreSQL or another production-grade database.

# 6. Requirements

The following requirements define the functional and non-functional behavior of each architectural component. These requirements serve as the primary implementation specification for the MVP and will later be refined into detailed Spec Kit artifacts.

---
## 6.1 Agent Orchestration Layer

### Functional Requirements

FR-AOL-1
The Agent Orchestration Layer shall interpret natural-language user requests.

FR-AOL-2
The Agent Orchestration Layer shall determine when protected tool invocations are required.

FR-AOL-3
The Agent Orchestration Layer shall generate standardized tool invocations for submission to ALPE.

FR-AOL-4
The Agent Orchestration Layer shall incorporate the applicable validation, context-resolution, or policy result and any tool execution result into the final response presented to the user.

FR-AOL-5
The Agent Orchestration Layer shall submit every proposed protected invocation to ALPE through the Standardized Tool Invocation interface and shall not invoke the MCP Server, a protected tool, or a downstream service directly.

### Quality Requirements

QR-AOL-1
The Agent Orchestration Layer shall remain independent of authorization and policy enforcement logic.

### Implementation Constraints

IC-AOL-1
The MVP shall implement the Agent Orchestration Layer as a deterministic rule-based agent emitting Standardized Tool Invocations.

## 6.2 Argument-Level Policy Enforcement (ALPE)

### Functional Requirements

FR-ALPE-1  
ALPE shall intercept every protected tool invocation before execution.

FR-ALPE-2  
ALPE shall validate incoming tool invocations against the standardized tool invocation interface defined in the Interface Specification.

FR-ALPE-3  
After invocation validation and any required trusted-context resolution succeed, ALPE shall construct a Standardized Policy Request for submission to the Policy Decision Point (PDP).

FR-ALPE-4  
ALPE shall submit every constructed policy request to the PDP before any protected tool executes.

FR-ALPE-5  
ALPE shall enforce the authorization decision returned by the PDP.

FR-ALPE-6  
ALPE shall prevent execution of any tool invocation that receives a deny decision.

FR-ALPE-7  
ALPE shall generate an audit event for every received protected tool invocation attempt regardless of outcome.

FR-ALPE-8
ALPE shall assign a unique audit correlation identifier when a protected invocation is received and before validating it.

FR-ALPE-9
ALPE shall coordinate trusted context resolution through a domain-neutral context-resolution boundary and shall not treat agent-supplied resource claims as trusted authorization facts. A context resolver shall supply facts rather than make or enforce an authorization decision.

FR-ALPE-10
ALPE shall forward an invocation to the MCP Server only after an allow decision and shall preserve the authorized tool name and arguments across that boundary.

### Quality Requirements

QR-ALPE-1  
ALPE shall remain independent of any specific AI orchestration framework.

QR-ALPE-2
For policy evaluation, ALPE shall depend only on the Policy Decision Point (PDP) interface and shall not depend on the implementation of the underlying policy evaluation engine.

QR-ALPE-3
Core ALPE behavior shall remain independent of the domain semantics implemented by a context resolver.

## 6.3 Policy Decision Point (PDP)

### Functional Requirements

FR-PDP-1  
The PDP shall evaluate each standardized policy request against the applicable authorization policies.

FR-PDP-2
The PDP shall return a structured decision containing, at minimum:

- an `allow` or `deny` outcome;
- a machine-readable reason code;
- a human-readable explanation;
- the identifier of the policy or rule responsible for the decision.

FR-PDP-3
The PDP shall not execute tools.

### Quality Requirements
QR-PDP-1  
Given the same standardized policy request and the same policy set, the PDP shall return the same authorization decision.

QR-PDP-2  
The PDP shall expose a stable interface so that ALPE does not depend on the implementation of the underlying policy evaluator.

### Implementation Constraints

IC-PDP-1  
The MVP shall implement the PDP using a custom deterministic policy evaluator contained within the application.

IC-PDP-2  
The interface between ALPE and the PDP shall permit the custom evaluator to be replaced by an external authorization system, such as OPA or a Cedar-based service, without changing ALPE's enforcement workflow.

## 6.4 Audit Store

### Functional Requirements

FR-AUDIT-1
The Audit Store shall persist a complete audit record for every received protected tool invocation attempt, including:

- available received invocation data;
- a validation failure code and explanation, if validation failed;
- the standardized policy request, if one was created;
- the authorization decision, if one was returned; and
- the execution or non-execution outcome.

FR-AUDIT-2
Each audit record shall be rooted in the audit correlation identifier assigned before validation and shall explicitly record when no Policy Request was created, no Policy Decision was requested, or execution was not attempted. The Audit Store shall not fabricate missing policy artifacts.

### Quality Requirements
QR-AUDIT-1  
Audit records shall preserve the relationship among the received invocation, every policy artifact that exists, and the final outcome so that each protected invocation attempt can be reconstructed and reviewed.

QR-AUDIT-2  
Audit records shall be readable independently of the agent’s conversational state.

### Implementation Constraints
IC-AUDIT-1 
The MVP shall persist audit records using SQLite.

IC-AUDIT-2
The MVP may additionally persist audit records as JSON for inspection and debugging.

## 6.5 MCP Server

### Functional Requirements

FR-MCP-1  
The in-process tool execution boundary shall expose the business capabilities required for the MVP as local mock tools.

FR-MCP-2
The MCP Server shall execute only tool invocations forwarded by ALPE after authorization.

FR-MCP-3  
The MCP Server shall invoke the tool identified in the authorized request using the exact authorized arguments.

FR-MCP-4
The MCP Server shall invoke the appropriate downstream service or API required to complete the requested business operation.

FR-MCP-5  
The MCP Server shall return a structured tool execution result through ALPE to the Agent Orchestration Layer (AOL) and make the execution outcome available for audit logging.

### Quality Requirements

QR-MCP-1  
The MCP Server shall expose stable tool interfaces that remain independent of the internal implementations of ALPE and the PDP.

QR-MCP-2  
Business logic within the MCP tools shall remain independent of authorization and policy-evaluation logic.

### Implementation Constraints

IC-MCP-1  
The MVP shall implement a local mock tool server as an in-process execution boundary function reachable only through ALPE.
## 6.6 Services and APIs

### Functional Requirements

FR-SVC-1  
The Services and APIs layer shall perform the domain-specific operations requested by the MCP Server.

FR-SVC-2  
The Services and APIs layer shall return a structured operation result to the MCP Server.

### Quality Requirements

QR-SVC-1  
Given the same request and underlying data state, the mock services shall produce the same result.

QR-SVC-2  
The Services and APIs layer shall remain independent of ALPE and PDP authorization logic.

### Implementation Constraints

IC-SVC-1  
The MVP shall use local mock services rather than external enterprise or third-party APIs.
## 6.7 User Interface

### Functional Requirements

FR-UI-1  
The User Interface shall allow a user to submit a natural-language request to the Agent Orchestration Layer.

FR-UI-2  
The User Interface shall display the agent’s final response.

FR-UI-3  
The User Interface shall display the available tool name and supplied arguments for each proposed protected invocation and identify required values that are missing or malformed.

FR-UI-4  
The User Interface shall display the authorization decision associated with a protected invocation when one exists, or the applicable validation, context-resolution, or policy-evaluation failure when no decision exists.

FR-UI-5  
The User Interface shall display the reason provided by the PDP for an authorization decision or the available failure code and explanation when no decision exists.

FR-UI-6  
The User Interface shall display the resulting tool execution outcome when execution occurs.

FR-UI-7  
The User Interface shall clearly indicate when a denied invocation or any pre-execution failure prevented execution.

### Quality Requirements

QR-UI-1  
The User Interface shall present invocation data, validation or policy results, and execution outcomes in a clear and distinguishable format.

QR-UI-2  
The User Interface shall remain independent of the internal implementations of ALPE, the PDP, and the MCP Server.

QR-UI-3  
The User Interface shall provide sufficient information to demonstrate the complete authorization workflow without requiring the user to inspect application logs or source code.

### Implementation Constraints

IC-UI-1  
The MVP shall use Flask to provide the web application backend.

IC-UI-2  
The MVP shall use a lightweight HTML, Bootstrap, and minimal JavaScript frontend.

IC-UI-3  
The MVP shall run locally and shall not require a separately deployed frontend application.
## 6.8 Project-Wide Implementation Constraints

IC-SYS-1  
The MVP shall be implemented primarily in Python unless otherwise specified by the implementation constraints of an individual architectural component.

IC-SYS-2  
All core backend components—including the Agent Orchestration Layer, ALPE, Policy Decision Point (PDP), Audit Store integration, MCP Server, and mock services—shall be implemented within a single Python application and source repository unless otherwise required by the selected framework or communication protocol.
