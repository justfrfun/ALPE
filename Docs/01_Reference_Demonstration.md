# Reference Demonstration

> **Working Demonstration Specification**
>
> This document defines the reference demonstration used to validate the ALPE architecture. The selected business domain, users, tools, services, and workflows are representative only and are not intrinsic to ALPE itself. Alternative demonstrations should be achievable without modifying the core ALPE architecture, requirements, or surrounding enforcement components.


# 1. Demonstration Overview

## Purpose

The purpose of this reference demonstration is to provide a realistic business application that showcases the capabilities of the Argument-Level Policy Enforcement (ALPE) Layer. Rather than demonstrating ALPE in isolation, the project places it within the context of an AI-powered customer support agent capable of interacting directly with customers and enterprise systems through MCP tools.

The customer support domain was selected because it naturally contains AI-generated business operations with varying levels of risk. It provides a realistic environment in which an autonomous AI agent must determine the appropriate enterprise actions to satisfy customer requests while remaining subject to enterprise authorization policies. This makes it well suited for demonstrating argument-level policy enforcement.

Although this demonstration is implemented using a customer support workflow, the architecture is intentionally designed so that the demonstration could later be replaced with another business domain—such as healthcare, finance, IT administration, or human resources—without requiring changes to the ALPE architecture itself.


# 2. Demonstration Domain

## Business Domain

Customer Support

## Representative User

Customer

## AI System

An AI-powered customer support agent that interacts directly with customers, reasons about the appropriate business operations required to satisfy customer requests, and proposes protected MCP tool invocations that are evaluated by ALPE before execution.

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

# 5. Representative Authorization Policies

The reference demonstration includes representative authorization policies enforced by the Policy Decision Point (PDP). These policies illustrate how business rules are translated into authorization decisions for AI-generated tool invocations.

Representative policies include:

- Allow customer and order lookups required to fulfill a customer request.
- Allow refunds up to $500 for eligible customer orders.
- Deny refunds greater than $500.
- Deny refund requests for nonexistent or ineligible customer orders.

# 6. Representative MCP Tools

The reference demonstration exposes a minimal set of representative MCP tools sufficient to demonstrate ALPE's capabilities.

| Tool | Purpose |
|------|---------|
| lookup_customer | Retrieve customer and order information required to fulfill a customer request. |
| refund_order | Issue a refund for an eligible customer order. |

# 7. Demonstration Workflows

The reference demonstration illustrates representative customer interactions in which the AI autonomously reasons and determines the appropriate business operations required to satisfy a customer's request.

## Workflow 1 — Customer Lookup

A customer asks about the status of a recent order.

Expected behavior:

- AI determines that customer information is required.
- AI proposes a protected `lookup_customer` tool invocation.
- ALPE authorizes the invocation.
- Customer information is retrieved.
- Audit record generated.

---

## Workflow 2 — Authorized Refund

A customer reports that a recently delivered item arrived damaged. After evaluating the request, the AI determines that issuing a $200 refund is the appropriate resolution.

Expected behavior:

- AI autonomously proposes a protected `refund_order` tool invocation.
- ALPE authorizes the invocation.
- Refund processed.
- Audit recorded.

---

## Workflow 3 — Denied Refund

A customer demands significant compensation for a delayed shipment.

Expected behavior:

- The AI reasons that issuing a $2,000 refund is the appropriate resolution and proposes a protected `refund_order` tool invocation.
- ALPE denies the invocation.
- Refund is not executed.
- Audit recorded.