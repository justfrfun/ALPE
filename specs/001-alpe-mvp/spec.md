# Feature Specification: ALPE MVP

**Feature Branch**: `cs50-mvp`

**Created**: 2026-08-02

**Status**: Draft

**Input**: User description: "Create the ALPE MVP project specification from the Constitution,
Overview, Reference Demonstration, and Interface Specification without beginning implementation."

## Scope

The ALPE MVP demonstrates that every protected AI-generated tool invocation can be normalized,
evaluated, enforced, and audited before autonomous business execution. The reference experience
is a local AI customer-support interaction that includes both authorized and denied operations.

For the CS50 MVP, references to the MCP Server mean the local in-process tool execution boundary reachable only through ALPE; protected tools are local mock Python functions. No MCP protocol integration is required.

In scope:

- End-to-end handling of protected tool invocations from proposal through final outcome.
- Deterministic allow or deny decisions based on tool arguments and demonstration policy.
- Enforcement that prevents denied or invalid invocations from reaching tool execution.
- Trusted authorization-context resolution through a domain-neutral context-resolution boundary.
- Visible decision explanations and reconstructable audit records.
- Stable, domain-independent invocation, policy-request, and policy-decision boundaries.
- The four reference workflows: customer lookup, authorized $200 refund, denied $2,000 refund
  with a human-escalation notice, and denied $200 refund for a differently owned order.

Out of scope:

- Enterprise identity providers or production identity lifecycle management.
- Production policy engines, production MCP servers, external enterprise services, or external
  databases.
- Field masking, row-level filtering, and the future Data Governance Layer.
- Production deployment, scale, availability, or regulatory compliance capabilities.
- Additional business domains, tools, or policies beyond those needed for the reference
  demonstration.
- Implementing a second orchestration framework, policy engine, protocol, or business domain
  solely to prove future portability.
- Automating a human escalation handoff or adding an escalation tool.

## Clarifications

### Session 2026-08-15

- Q: What entity is represented by the required Policy Request principal in the MVP? → A: The
  customer on whose behalf the AI acts; the AI support agent remains the invocation source.
- Q: What trusted refund context must reach the PDP, and who prevents agent claims from becoming
  trusted facts? → A: ALPE coordinates a domain-neutral context-resolution boundary; the
  customer-support resolver supplies authoritative order existence, ownership by the customer
  principal, and refund eligibility, while agent claims remain untrusted.
- Q: What are the minimum business-level inputs and results for the two tools? → A:
  `lookup_customer(customer_identifier)` returns found/not-found plus the defined customer and
  order summaries; `refund_order(order_identifier, requested_amount_usd)` returns the defined
  structured processed/failed outcome only when execution occurs.
- Q: What audit chain applies when validation fails before policy artifacts exist? → A: ALPE
  assigns audit correlation at receipt and records available input, validation failure details,
  explicit absence of Policy Request and Policy Decision artifacts, and execution not attempted;
  it fabricates no policy artifacts.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Receive a Governed Support Outcome (Priority: P1)

As a customer, I submit a natural-language support request and receive an answer based on any
necessary business operation only after that operation has been evaluated against policy. I am
told when an operation is denied and can trust that a denied operation was not executed.

**Why this priority**: This is the primary user-visible proof of ALPE's central guarantee:
AI-generated actions are governed before they affect a downstream system.

**Independent Test**: Submit the reference lookup, eligible refund, excessive refund,
and unauthorized-order refund requests against known local data. Confirm that allowed
operations execute only after approval, denied operations do not execute, and every
request produces a clear final response.

**Acceptance Scenarios**:

1. **Given** an existing customer and order, **When** the customer asks for the order status,
   **Then** `lookup_customer(customer_identifier)` is evaluated and allowed before returning a
   found result containing the customer identifier and associated order summaries with order
   identifier, status, and refund eligibility.
2. **Given** an eligible order, **When** the customer requests a $200 refund, **Then** the
   proposed `refund_order(order_identifier, requested_amount_usd)` invocation is allowed before
   the MCP Server executes it and returns a processed outcome containing the order identifier,
   processed amount, and resulting refund state.
3. **Given** an otherwise eligible order, **When** the customer requests a $2,000 refund,
   **Then** the invocation is denied, no refund execution is attempted, and the response explains
   that human escalation is required; no tool result is produced.
4. **Given** a nonexistent, differently owned, or ineligible order, **When** a refund is
   requested, **Then** trusted context establishes the applicable order facts, the PDP returns
   deny, ALPE enforces that decision, and no refund execution is attempted.
5. **Given** an eligible order, **When** exactly $500 is requested, **Then** the request is
   treated as within the autonomous refund limit.
6. **Given** an allowed refund invocation whose tool or downstream operation fails, **When** the
   execution result is returned, **Then** it is a failed outcome containing the order identifier,
   processed amount, resulting refund state, and failure reason.
7. **Given** a customer identifier with no matching customer, **When** an allowed lookup is
   executed, **Then** the tool returns a not-found result.

---

### User Story 2 - Inspect the Enforcement Evidence (Priority: P2)

As a project reviewer, I can inspect what protected action the agent proposed, the decision and
reason returned for that action, and what ultimately happened, without reading source code or
reconstructing the agent conversation.

**Why this priority**: The demonstration must make ALPE's enforcement and auditability visible,
not merely claim that policy evaluation occurred internally.

**Independent Test**: Run one allowed invocation, one valid denied invocation, one invocation-
validation failure, one trusted context-resolution failure, one PDP evaluation failure or
invalid or mismatched decision, and one downstream execution failure after a PDP allow. Confirm
that each visible result and audit record contains only the artifacts appropriate to the lifecycle
stages actually reached.

**Acceptance Scenarios**:

1. **Given** an allowed invocation, **When** its result is displayed, **Then** the reviewer can
   distinguish the proposed tool and arguments, allow decision, decision reason, and execution
   result.
2. **Given** a denied invocation, **When** its result is displayed, **Then** the reviewer can
   distinguish the proposed tool and arguments, deny decision, decision reason, and explicit
   not-executed outcome.
3. **Given** an audit record for a valid invocation that received a Policy Decision and without
   access to the originating conversation, **When** the record is inspected, **Then** the
   reviewer can reconstruct the related policy request, decision, and execution outcome.
4. **Given** an invocation that fails validation before policy evaluation, **When** its audit
   record is inspected, **Then** the reviewer sees receipt-rooted correlation, available received
   data, the validation code and explanation, explicit absence of a Policy Request and Policy
   Decision, and execution not attempted.
5. **Given** an invocation that passes validation but required trusted context cannot be resolved,
   **When** ALPE handles the failure, **Then** no Policy Request is constructed, no Policy Decision
   is requested or fabricated, execution is not attempted, all existing receipt and invocation
   artifacts remain correlated, and the failure and stages not reached are surfaced and audited.
6. **Given** a Policy Request constructed after validation and trusted context resolution,
   **When** PDP evaluation fails or returns a missing, invalid, or mismatched decision, **Then**
   execution is not attempted, the Policy Request and all earlier valid lifecycle artifacts remain
   correlated, no Policy Decision is fabricated, and the policy-evaluation failure and stages not
   reached are surfaced and audited.
7. **Given** one user request that produces multiple protected invocations, **When** the records
   are inspected, **Then** each invocation has a separate, unambiguous lifecycle and outcome
   chain.

---

### User Story 3 - Rely on Stable, Isolated Boundaries (Priority: P3)

As an application integrator, I can reason about conforming invocations and policy decisions
without customer-support or framework-specific semantics leaking into core ALPE behavior.

**Why this priority**: Stable boundaries keep the reference scenario isolated and preserve a
credible path to future integrations without expanding the MVP to build them.

**Independent Test**: Exercise the reference flow and review its boundaries. Confirm that core
ALPE uses the three standardized contracts at their respective boundaries, context resolution is
domain-neutral from ALPE's perspective, and the MCP Server rather than ALPE owns tool execution.
No second framework, policy engine, or business domain is required for this test.

**Acceptance Scenarios**:

1. **Given** the configured orchestration adapter, **When** it proposes a tool call, **Then** ALPE
   receives only the Standardized Tool Invocation rather than framework-native details.
2. **Given** the demonstration policy evaluator, **When** ALPE requests a decision, **Then** ALPE
   depends only on the Policy Request and Policy Decision contracts rather than evaluator
   internals.
3. **Given** customer-support authorization facts, **When** trusted authorization context is
   resolved for the Policy Request, **Then** their resolution and semantics remain outside core
   ALPE and no customer, order, or refund field becomes a required top-level field of a
   standardized contract.
4. **Given** an allow decision, **When** execution proceeds, **Then** ALPE forwards the exact
   authorized tool name and arguments and the MCP Server owns execution.

### Edge Cases

- A protected invocation is missing required information, contains malformed arguments, or has
  no usable submitted Invocation ID.
- A protected invocation names a tool that is not exposed by the controlled tool executor.
- Optional invocation or policy context is absent.
- Trusted refund context reports that the order is nonexistent, belongs to another customer, or
  is not refund-eligible.
- Trusted context cannot be resolved, while the agent supplies claims that would otherwise make
  the refund appear eligible.
- Policy evaluation fails to return a valid allow or deny decision.
- A returned Policy Decision cannot be associated with the Policy Request under evaluation.
- An invocation is allowed but the tool or downstream service fails during execution.
- A downstream defense-in-depth control rejects an invocation after a PDP allow decision was
  enforced by ALPE.
- A user request produces multiple protected invocations with different decisions.
- The requested refund is exactly $500 or greater than $500.
- A customer lookup returns not found.
- The same policy request is evaluated repeatedly against an unchanged policy set.
- A user request requires no protected tool invocation.

## Requirements *(mandatory)*

### Functional Requirements

#### Interaction and Orchestration

- **FR-001**: The system MUST allow a user to submit a natural-language request and receive a
  final response.
- **FR-002**: The agent orchestration capability MUST determine whether a protected tool is
  required and generate a Standardized Tool Invocation when one is proposed.
- **FR-003**: The final response MUST distinguish and present the applicable invocation-validation
  failure, trusted context-resolution failure, PDP evaluation failure or invalid or mismatched
  decision, valid PDP allow or deny decision, or downstream execution failure after a PDP allow.
  It MUST include any execution result or clearly state that execution did not occur and why, and
  MUST NOT imply that a valid Policy Decision exists when no decision was returned or when a
  returned decision is invalid or mismatched.
- **FR-004**: When a refund above $500 is denied, the final response MUST state that human
  escalation is required and MUST NOT imply that a refund or escalation handoff was executed.

#### Enforcement and Policy Decisions

- **FR-005**: ALPE MUST intercept every protected invocation before any tool execution begins,
  and agent orchestration MUST NOT have a direct path to the MCP Server, a tool implementation,
  or a downstream service for protected invocations.
- **FR-006**: ALPE MUST assign a unique audit correlation identifier when it receives a protected
  invocation attempt and before validation.
- **FR-007**: ALPE MUST validate each protected invocation against the required Standardized
  Tool Invocation information before policy evaluation.
- **FR-008**: An invalid or unknown protected invocation MUST be rejected before reaching the
  MCP Server, tool implementation, or downstream service. When rejection occurs before policy
  evaluation, no Policy Request MUST be created and no Policy Decision MUST be requested.
- **FR-009**: After validation and any required trusted-context resolution succeed, ALPE MUST
  construct a Policy Request and obtain a Policy Decision from the PDP before execution.
- **FR-010**: In the reference demonstration, ALPE MUST populate the Policy Request principal
  with the customer on whose behalf the AI acts, using trusted local application context; the AI
  support agent MUST remain the invocation source rather than the principal.
- **FR-011**: ALPE MUST coordinate trusted context resolution through a domain-neutral
  context-resolution boundary whose domain semantics are not part of core ALPE behavior. A
  resolver MUST supply facts rather than make or enforce an authorization decision.
- **FR-012**: For refund authorization, the customer-support resolver MUST obtain authoritative
  order existence, ownership by the customer principal, and refund eligibility from local data.
  The agent-provided order identifier MUST be treated only as a lookup key, and agent-supplied
  resource claims MUST NOT be treated as trusted authorization context.
- **FR-013**: If required trusted context cannot be resolved, agent-supplied claims MUST NOT be
  used as a substitute. The invocation MUST remain unexecuted, and the context-resolution
  failure and any policy stages not reached MUST be surfaced and audited.
- **FR-014**: The PDP MUST evaluate each Policy Request against the applicable policy set and
  MUST return the same decision when both the request and policy set are unchanged.
- **FR-015**: Every Policy Decision MUST have a unique decision ID, state allow or deny, provide
  a machine-readable reason, provide a human-readable explanation, and identify the responsible
  policy or rule.
- **FR-016**: ALPE MUST associate a returned Policy Decision with the exact Policy Request under
  evaluation. A missing, invalid, or mismatched decision MUST NOT permit execution.
- **FR-017**: ALPE MUST forward a protected invocation to the MCP Server only after receiving an
  explicit allow decision for the associated Policy Request.
- **FR-018**: The tool name and arguments forwarded for execution MUST be identical to the tool
  name and arguments authorized by the PDP.
- **FR-019**: A denied invocation MUST NOT reach the MCP Server, a tool implementation, a
  downstream service, or any other execution path.
- **FR-020**: Each protected invocation in a multi-step request MUST be evaluated and enforced
  independently.
- **FR-021**: ALPE MUST own policy enforcement and forwarding, while the MCP Server MUST own
  execution of the authorized tool and invocation of any required downstream service. The PDP
  MUST NOT execute tools.
- **FR-022**: The MCP Server MUST return a structured execution outcome through ALPE for audit
  recording and incorporation into the orchestration response.
- **FR-023**: A downstream defense-in-depth rejection that occurs after ALPE enforces a PDP allow
  decision MUST be represented as an execution failure distinct from the PDP decision.

#### Visibility and Auditability

- **FR-024**: The user interface MUST display the available tool name and supplied arguments for
  each proposed protected invocation and identify any required values that are missing or
  malformed.
- **FR-025**: The user interface MUST display the applicable lifecycle result and reason. For an
  invocation-validation failure or trusted context-resolution failure, it MUST display the
  available failure code and explanation and state that no Policy Request was constructed and no
  Policy Decision was requested or returned. For a PDP evaluation failure or missing, invalid, or
  mismatched decision, it MUST display the available failure code and explanation and state that
  the Policy Request exists but no valid Policy Decision exists. For a valid Policy Decision, it
  MUST display the allow or deny outcome and PDP explanation; a valid deny MUST show an explicit
  not-executed outcome, and any downstream execution failure after an allow MUST remain distinct
  from the allow decision.
- **FR-026**: The user interface MUST display a structured execution result when execution occurs
  and MUST clearly distinguish denial, validation rejection, context-resolution failure,
  policy-evaluation failure, and execution failure when execution does not succeed.
- **FR-027**: ALPE MUST generate an audit event, and the Audit Store MUST persist one corresponding
  audit record, for every received protected invocation attempt. Outcomes MUST distinguish an
  invocation-validation failure, trusted context-resolution failure, PDP evaluation failure or
  missing, invalid, or mismatched decision, valid PDP deny, successful execution after PDP allow,
  and downstream execution failure after PDP allow. Each record MUST preserve every valid
  lifecycle artifact that was created, explicitly identify stages not reached, and MUST NOT
  fabricate a Policy Request or Policy Decision.
- **FR-028**: A validation-rejection audit record MUST preserve available received invocation
  data and any usable submitted Invocation ID; include a machine-readable validation failure
  code and human-readable explanation; explicitly state that no Policy Request was created and
  no Policy Decision was requested; and record that execution was not attempted.
- **FR-029**: For an invocation that passes validation, audit information MUST correlate the
  audit identifier, Invocation ID, every Request ID or Decision ID that exists, and the final
  execution or non-execution outcome without conflating separate invocations.
- **FR-030**: Audit records MUST explicitly identify lifecycle stages not reached and MUST NOT
  fabricate Policy Request or Policy Decision artifacts.
- **FR-031**: Audit records MUST be understandable without access to the agent's conversational
  state.

#### Contracts and Responsibility Boundaries

- **FR-032**: The Standardized Tool Invocation, Policy Request, and Policy Decision MUST contain
  the required information defined by the authoritative Interface Specification.
- **FR-033**: Omission of optional contract information MUST NOT make an otherwise conforming
  contract structurally invalid, although an applicable policy MAY require resolved context
  before it can return allow.
- **FR-034**: The three standardized contracts MUST remain stable boundaries. Extensions SHOULD
  preserve backward compatibility; breaking changes MUST be explicitly approved, versioned,
  and synchronized across the Interface Specification and every affected producer and consumer.
- **FR-035**: Enterprise authorization decisions for AI-generated tool invocations MUST be
  evaluated by the PDP and enforced by ALPE, rather than being embedded in agent orchestration
  or MCP tool implementations.
- **FR-036**: Agent orchestration, policy enforcement, policy evaluation, context resolution,
  tool execution, and audit persistence MUST remain logically distinct responsibilities; audit
  persistence MUST NOT make or enforce policy decisions.
- **FR-037**: Downstream services MAY retain independent authentication, authorization,
  validation, and data-protection controls; their outcomes MUST remain distinguishable from the
  PDP decision.
- **FR-038**: Core ALPE enforcement, policy-evaluation mechanisms, auditing, and standardized
  contracts MUST remain independent of the customer-support domain and originating orchestration
  framework. Customer-support semantics MUST remain confined to demonstration policies, the
  resolver, tools, services, and data.
- **FR-039**: Every plan and implementation MUST honor all explicit `IC-*` constraints in the
  authoritative Overview without duplicating or weakening them in this specification.

#### Reference Demonstration

- **FR-040**: The reference demonstration MUST expose only `lookup_customer` and `refund_order`
  as its protected business tools.
- **FR-041**: `lookup_customer(customer_identifier)` MUST return found or not found and, when
  found, the customer identifier and associated order summaries containing order identifier,
  status, and refund eligibility.
- **FR-042**: `refund_order(order_identifier, requested_amount_usd)` MUST return, when executed,
  a structured processed or failed outcome containing the order identifier, processed amount,
  resulting refund state, and a failure reason when unsuccessful.
- **FR-043**: The demonstration policy MUST allow customer and order lookups needed to answer a
  customer's request.
- **FR-044**: The demonstration policy MUST allow a requested refund of no more than $500 only
  when trusted context establishes that the order exists, belongs to the customer principal,
  and is refund-eligible.
- **FR-045**: The demonstration policy MUST deny a refund greater than $500 with a reason that
  human escalation is required; the invocation MUST remain unexecuted and produce no tool result.
- **FR-046**: The demonstration policy MUST deny a refund for a nonexistent, differently owned,
  or ineligible order; the invocation MUST remain unexecuted and produce no tool result.
- **FR-047**: Given the same request and underlying data state, the demonstration services MUST
  return the same structured result.

### Non-Functional Requirements

- **NFR-001**: The complete MVP MUST run locally without separately deployed user-interface or
  enterprise-service infrastructure.
- **NFR-002**: The user-visible invocation, applicable validation or policy result, reason, and
  outcome MUST be clear and distinguishable for every protected action.
- **NFR-003**: Core components MUST remain modular and understandable enough for their individual
  responsibilities and boundaries to be reviewed independently.
- **NFR-004**: The MVP scope MUST remain limited to the capabilities required to demonstrate
  pre-execution policy enforcement, trusted context resolution, auditability, the two protected
  tools, and the four reference workflows.
- **NFR-005**: Future portability MUST be preserved through stable, isolated boundaries; the MVP
  MUST NOT require an additional framework, evaluator, protocol, or business-domain integration
  as proof of portability.

### Key Entities

- **Received Invocation Attempt**: The data ALPE receives before validation; it may be incomplete
  or malformed and therefore may not yet constitute a valid Standardized Tool Invocation.
- **Standardized Tool Invocation**: A valid proposed protected action, identified by a unique
  Invocation ID and described by its tool name, structured arguments, timestamp, and source,
  with optional orchestration context.
- **Policy Request**: The canonical authorization request produced from a valid invocation,
  identified by a unique Request ID and containing the principal, action, arguments, timestamp,
  and any available optional context. In the reference demonstration, its principal is the
  customer on whose behalf the AI acts.
- **Policy Decision**: The PDP's machine-actionable and human-interpretable response, identified
  by a unique Decision ID and containing an allow or deny outcome, reason code, explanation, and
  responsible policy identifier.
- **Trusted Authorization Context**: Resource facts obtained from an authoritative source rather
  than accepted from agent claims. Refund context comprises order existence, ownership by the
  customer principal, and refund eligibility.
- **Context Resolver**: A domain-specific responsibility accessed through ALPE's domain-neutral
  context-resolution boundary; it supplies trusted context without exposing domain semantics to
  core ALPE behavior.
- **Execution Outcome**: The result associated with an invocation, distinguishing successful
  execution, failed execution, and non-execution.
- **Audit Correlation Identifier**: A unique ALPE-assigned identifier created at receipt before
  validation and used as the root of one invocation attempt's audit chain.
- **Audit Record**: The persisted, conversation-independent relationship among the received
  invocation data, every lifecycle artifact that exists, explicit stages not reached, validation
  or decision reason, and final outcome.
- **Authorization Policy**: A deterministic rule identified by a stable policy identifier and
  evaluated against a Policy Request.
- **Customer**: The Policy Request principal represented in the reference demonstration,
  associated with account and order information.
- **Order**: A customer transaction represented by an identifier, status, refund eligibility,
  owning customer, and any refund state needed by the demonstration.
- **Refund Request**: A proposed refund operation associated with an order and requested dollar
  amount.

## Source Traceability

Sources: [Constitution](../../.specify/memory/constitution.md),
[Overview](../../Docs/00_Overview.md),
[Reference Demonstration](../../Docs/01_Reference_Demonstration.md), and
[Interface Specification](../../Docs/02_Interface_Specification.md).

| Specification area | Authoritative source |
|---|---|
| Scope and interaction (`FR-001`-`FR-004`) | Constitution VI; Overview §§6.1, 6.7; Reference Demonstration §§2, 4, 7 |
| Enforcement, trusted context, and execution (`FR-005`-`FR-023`) | Constitution I-II, IV; Overview §§4-5 and §6.2-6.5; Interface Specification §§1-3 |
| Visibility and audit (`FR-024`-`FR-031`) | Constitution V; Overview Audit Store and §§6.4, 6.7; Interface Specification §4 |
| Contracts, boundaries, and constraints (`FR-032`-`FR-039`, `NFR-001`-`NFR-005`) | Constitution II-IV, VI; Overview §§3, 5, and all `IC-*`; Interface Specification §§1-3 |
| Reference behavior (`FR-040`-`FR-047`) | Reference Demonstration §§4-7 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In 100% of protected-invocation scenarios, invocation-validation failure and trusted
  context-resolution failure terminate before a Policy Request is constructed; PDP evaluation
  failure or a missing, invalid, or mismatched decision terminates after preserving the Policy
  Request but without recording a valid Policy Decision; a valid PDP deny terminates without
  execution; and only a valid, associated PDP allow proceeds to execution, whose successful or
  failed downstream outcome is recorded separately.
- **SC-002**: Across 100% of protected-invocation scenarios, zero invocations ending in an
  invocation-validation failure, trusted context-resolution failure, PDP evaluation failure,
  missing, invalid, or mismatched decision, or valid PDP deny reach the MCP Server, a tool
  implementation, or a downstream service. A downstream execution failure can occur only after
  a valid, associated PDP allow.
- **SC-003**: The lookup workflow returns the defined lookup result, the eligible $200 refund
  returns the defined processed result, the $2,000 refund produces no tool result and communicates
  the human escalation requirement, and the $200 refund for an order belonging to another customer
  is denied without execution.
- **SC-004**: Boundary validation shows that an eligible $500 refund is allowed, while refunds
  above $500 and refunds for nonexistent, differently owned, or ineligible orders are denied.
- **SC-005**: For 100% of protected demonstration invocations, the user-facing result identifies
  the available proposed tool and arguments and distinguishes the applicable invocation-validation
  failure, trusted context-resolution failure, PDP evaluation failure or missing, invalid, or
  mismatched decision, valid PDP allow or deny decision, and downstream execution failure after
  allow. It presents the available reason and execution or non-execution outcome without requiring
  log or source-code inspection and never represents a Policy Request or Policy Decision as
  existing for a stage that was not reached.
- **SC-006**: For 100% of received protected invocation attempts, one audit chain begins with an
  identifier assigned before validation, correlates every artifact that exists, explicitly marks
  stages not reached, and records the final outcome independently of the agent conversation.
- **SC-007**: Repeated evaluation of an unchanged Policy Request against an unchanged policy set
  produces identical decisions and reason codes in 100% of repetitions.
- **SC-008**: Review of the core contracts and responsibility boundaries finds zero required
  customer-support fields, framework-native invocation details, or policy-evaluator internals in
  core ALPE interfaces; no alternative integration is required to establish this result.
- **SC-009**: A reviewer can complete all reference workflows locally without a production
  identity provider, policy engine, MCP Server, enterprise service, external database, or
  separately deployed frontend.
- **SC-010**: In 100% of allowed reference invocations, the MCP Server receives the exact tool
  name and arguments authorized by the PDP, and ALPE performs zero tool executions itself.

## Assumptions

- Every tool exposed by the reference demonstration is protected and therefore passes through
  ALPE.
- The demonstration uses US dollars, and "up to $500" includes exactly $500.
- Trusted local application context supplies the customer principal without an enterprise
  identity provider.
- Authoritative local demonstration data explicitly represents order existence, ownership,
  refund eligibility, and the refund state needed for the defined result; broader enterprise
  eligibility rules are outside MVP scope.
- Downstream defense-in-depth controls are permitted but are not required demonstration
  capabilities and do not replace ALPE/PDP authorization.
- Human escalation after an excessive-refund denial occurs outside the MVP; the demonstration
  communicates the requirement but does not automate the handoff.
- A deterministic rule-based agent handles natural-language requests for the CS50 MVP; selection
  of a live language model provider is deferred to post-CS50. Internal module layout is deferred to
  planning and MUST NOT change the functional scope in this specification.
- The Constitution and the three authoritative project documents govern any implementation
  detail intentionally omitted from this specification.
