# Reference Demonstration

> **Working Demonstration Specification**
>
> This document defines the reference demonstration used to validate the ALPE architecture. The selected business domain, users, tools, services, resolver semantics, and workflows are representative only and are not intrinsic to ALPE itself. Alternative demonstrations should be achievable by replacing those demonstration-specific elements without modifying core ALPE components or standardized contracts.


# 1. Demonstration Overview

## Purpose

The purpose of this reference demonstration is to provide a realistic business application that showcases the capabilities of the Argument-Level Policy Enforcement (ALPE) Layer. Rather than demonstrating ALPE in isolation, the project places it within the context of an AI-powered customer support agent capable of interacting directly with customers and enterprise systems through MCP tools.

The customer support domain was selected because it naturally contains AI-generated business operations with varying levels of risk. It provides a realistic environment in which an autonomous AI agent must determine the appropriate enterprise actions to satisfy customer requests while remaining subject to enterprise authorization policies. This makes it well suited for demonstrating argument-level policy enforcement.

Although this demonstration is implemented using a customer support workflow, the architecture is intentionally designed so that the demonstration could later be replaced with another business domain—such as healthcare, finance, IT administration, or human resources—without requiring changes to the ALPE architecture itself.


# 2. Demonstration Domain

## Business Domain

Customer Support

## Representative User

Customer. In the MVP, the customer on whose behalf the AI acts is the required Policy Request principal. The AI support agent remains the source of the proposed invocation rather than the principal.

## AI System

An AI-powered customer support agent that interacts directly with customers, reasons about the appropriate business operations required to satisfy customer requests, and proposes protected MCP tool invocations that are submitted by ALPE to the PDP and enforced by ALPE before execution.

## Primary Goal

Demonstrate how ALPE governs AI-generated tool invocations before autonomous business operations are executed.


# 3. Demonstration Scope

The reference demonstration illustrates how ALPE governs AI-generated tool invocations within an autonomous AI customer support environment. The demonstration focuses on end-to-end authorization of AI-generated business operations rather than the underlying customer support functionality itself.

The demonstration includes:

- A customer interacting directly with an AI customer support agent.
- AI reasoning that results in one or more proposed MCP tool invocations.
- Argument-level authorization decisions.
- Authorized and denied autonomous business operations.
- Audit logging of protected tool invocations.
- Representative downstream business services.

The demonstration intentionally excludes enterprise identity providers, production policy engines, external databases, and other infrastructure not required to validate the ALPE architecture.

# 4. Representative Business Rules

The following business rules govern the customer support environment used in the reference demonstration.

- Customers may request account information, order information, and refunds through the AI customer support agent.
- The AI customer support agent may retrieve customer and order information necessary to fulfill a customer's request.
- The AI customer support agent may autonomously issue refunds up to $500 for eligible customer orders.
- Refund requests exceeding $500 require escalation and shall not be executed autonomously.
- The AI customer support agent shall not execute business operations beyond its delegated authority.

For the MVP, escalation means that the deny reason and final response clearly tell the customer that human escalation is required. The MVP does not automate the subsequent human handoff or add an escalation tool.

# 5. Representative Authorization Policies

The reference demonstration includes representative authorization policies enforced by the Policy Decision Point (PDP). These policies illustrate how business rules are translated into authorization decisions for AI-generated tool invocations.

Representative policies include:

- Allow customer and order lookups required to fulfill a customer request.
- Allow refunds up to $500 only when trusted context establishes that the order exists, belongs to the customer principal, and is refund-eligible.
- Deny refunds greater than $500.
- Deny refund requests for nonexistent, differently owned, or ineligible customer orders.

## Trusted Context Resolution

ALPE coordinates trusted authorization-context resolution through a domain-neutral context-resolution boundary. For this demonstration, a customer-support-specific resolver backed by authoritative local data supplies order existence, ownership by the customer principal, and refund eligibility to the Policy Request.

The agent-provided order identifier is only a lookup key. Agent-supplied claims about existence, ownership, or eligibility shall not be treated as trusted authorization context, and core ALPE behavior shall remain independent of the resolver's customer-support semantics.

# 6. Representative MCP Tools

The reference demonstration exposes a minimal set of representative MCP tools sufficient to demonstrate ALPE's capabilities.

| Tool | Minimum business input | Observable execution result |
|------|------------------------|-----------------------------|
| `lookup_customer` | `customer_identifier` | Found or not found; when found, the customer identifier and associated order summaries containing order identifier, status, and refund eligibility. |
| `refund_order` | `order_identifier`, `requested_amount_usd` | A structured processed or failed outcome containing the order identifier, processed amount, resulting refund state, and a failure reason when unsuccessful. |

A denied protected tool invocation produces no tool execution result because execution never occurs.

# 7. Demonstration Workflows

The reference demonstration illustrates representative customer interactions in which the AI autonomously reasons and determines the appropriate business operations required to satisfy a customer's request.

## Workflow 1 — Customer Lookup

A customer asks about the status of a recent order.

Expected behavior:

- AI determines that customer information is required.
- AI proposes a protected `lookup_customer(customer_identifier)` tool invocation.
- The PDP returns allow, and ALPE enforces that decision.
- The MCP Server executes the authorized lookup invocation.
- The lookup result states whether the customer was found and, when found, returns the defined customer and order summary information.
- Audit record generated.

---

## Workflow 2 — Authorized Refund

A customer reports that a recently delivered item arrived damaged. After evaluating the request, the AI determines that issuing a $200 refund is the appropriate resolution.

Expected behavior:

- AI autonomously proposes a protected `refund_order(order_identifier, requested_amount_usd)` tool invocation.
- Trusted context establishes that the order exists, belongs to the customer principal, and is refund-eligible; the requested amount is within the $500 autonomous refund limit.
- The PDP returns allow, and ALPE enforces that decision.
- The MCP Server executes the authorized invocation and returns the structured refund outcome.
- Audit recorded.

---

## Workflow 3 — Denied Refund

A customer demands significant compensation for a delayed shipment.

Expected behavior:

- The AI reasons that issuing a $2,000 refund is the appropriate resolution and proposes a protected `refund_order` tool invocation.
- The PDP returns deny with a reason that human escalation is required, and ALPE enforces that decision.
- Refund is not executed.
- No tool result is produced, and the final response communicates the escalation requirement.
- Audit recorded.

---

## Workflow 4 — Denied Refund Based on Trusted Context

A customer requests a $200 refund for an order that does not belong to them.

Expected behavior:

- The AI proposes a protected `refund_order(order_identifier, requested_amount_usd)` tool invocation.
- ALPE coordinates trusted context resolution, which establishes that the order belongs to a different customer.
- The PDP returns deny based on the trusted ownership facts, and ALPE enforces that decision.
- The refund is not executed, and no tool execution result is produced.
- The final response explains that the refund cannot be processed.
- Audit recorded.