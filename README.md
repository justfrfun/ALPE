# ALPE

Argument-Level Policy Enforcement Layer

ALPE is a framework-agnostic policy enforcement layer that governs AI-generated tool invocations before they are executed against enterprise systems.

This repository contains:

- Architecture documentation
- Reference demonstration
- Interface specification
- Spec Kit artifacts
- Source implementation

## CS50 MVP scope

The `cs50-mvp` branch uses Python 3.12, Flask, SQLite, a deterministic rule-based agent and local Python tools behind an in-process execution boundary. See the [v1.1.0 constitution amendment](.specify/memory/constitution.md) for the binding implementation guardrails. LangGraph, a live LLM, FastAPI and a real MCP server are deferred to post-CS50; `main` preserves the long-term architecture.
