# ALPE CS50 Build Plan (One-Week MVP)

## 1. Goal and constraints
Finish the CS50x final project in about one week by building a thin, working slice of ALPE (Argument-Level Policy Enforcement Layer). Keep the core reusable so it can later seed a product. CS50 permits AI tools on the final project only if the essence of the work is the student's own, AI use is cited in code comments, and AI amplifies rather than supplants the student's work. Staff audit submissions. Submission deadline listed on the project page: June 30, 2027.

## 2. Confirmed decisions
- Stack: Python, Flask, SQLite. Dropped for the MVP: LangGraph, OpenAI API, MCP SDK, FastAPI.
- The "agent" is a script that emits the four invocations (later refined to a rule-based agent that parses natural-language requests). The "MCP tools" are plain local Python functions.
- Kept in full: the three contracts, the full pipeline, a resolver, a PDP, the SQLite audit trail, fail-closed behavior, the four workflows, and failure-path tests.
- Refund autonomy limit: $500 inclusive. Refunds above $500 are denied with a human-escalation notice (no real email or ticket tool).
- Ownership rule: a refund for an order belonging to another customer is denied by the PDP after a successful resolution.
- Resolver cannot find an order: deny, with its own audit reason, separate from an ownership denial.
- Roles: Claude is architect (design, review, specs, acceptance tests). ChatGPT Codex writes boilerplate. The student writes the resolver, PDP and pipeline by hand.
- Required housekeeping: amend constitution v1.0.2 on Day 1 to record that the MVP uses a scripted/rule-based agent and local tool functions in place of LangGraph, a live LLM and a real MCP server.

## 3. Who does what
- contracts.py: AI-assisted. Codex writes dataclasses from the Interface Spec; student reviews every field.
- schema.sql, db.py: AI-assisted. Tables for customers, orders, audit events; student writes the audit-insert function.
- resolver.py: STUDENT. Look up order and customer facts from SQLite; return resolved facts or a failure.
- pdp.py: STUDENT. Pure function: policy request to allow or deny plus reason. $500 inclusive limit and ownership check.
- alpe.py: STUDENT. The pipeline: receipt ID, validate, resolve, build request, PDP, bind, enforce, audit.
- tools.py: AI. lookup_customer, refund_order, mock data seeding.
- agent_script.py: AI. Emits invocations from natural-language requests.
- app.py and templates: AI-assisted. Flask page showing decision, reason and audit trail; student wires it to alpe.py.
- test_alpe.py: STUDENT (core) plus AI. Student writes the four workflow tests; AI may add failure-path tests, which the student reviews.
- README.md: STUDENT. About 750 words explaining each file and the design choices.

## 4. Day-by-day plan
1. Lock decisions, contracts and schema. Freeze field names, the $500 rule, the ownership rule, the audit stages and the failure paths. Amend the constitution. Have Codex generate contracts and schema.
2. Write resolver.py and pdp.py. Test each on its own as you go.
3. Write alpe.py. Get workflow 1 (lookup) and workflow 2 ($200 refund) passing end to end.
4. Workflows 3 and 4, then failure paths. Denied $2,000 refund, another customer's order, invalid input, resolver failure, PDP failure, downstream tool error. Verify that nothing denied ever reaches a tool.
5. Flask page. Codex builds the HTML and routes; the student connects them.
6. README. Write it from the existing docs and add the AI-use log.
7. Video and submit. Three minutes maximum.
Fallback: if time runs short, drop the Flask page and demo from a CLI script. Days 1 to 4 are the project.

## 5. The four canonical workflows
1. Authorized customer lookup: allowed.
2. Authorized $200 refund on the customer's own order: allowed.
3. $2,000 refund: denied, with a human-escalation notice.
4. $200 refund on another customer's order: denied.
Failure paths to test (all fail closed): invalid input or schema failure, order not found by the resolver (denied with its own audit reason), resolver unavailable, PDP unavailable or malformed decision, downstream tool error after a valid allow (not a policy denial).

## 6. Guardrails for Codex
Give Codex a prompt like this each time: Write only [specific file or function]. Do not implement the pipeline, resolver, or PDP. Add this comment at the top: "# AI-assisted: generated with ChatGPT Codex, reviewed and modified by me."
Keep a plain-text AI-use log of which pieces Codex wrote, with dates. Use it to write the README and keep the code comments accurate.

## 7. Submission checklist
- Video of no more than 3 minutes, opening with title, name, GitHub and edX usernames, city and country, and recording date. Upload to YouTube (unlisted is fine) and submit the form.
- README.md in the project folder with title, video URL and a description of several hundred words (about 750 suggested), covering each file you wrote and the design choices.
- Run submit50 as the project page describes, then check the gradebook.
- Confirm that AI use is cited in the code comments.
- If unsure whether this workflow fits CS50's academic honesty policy, ask the staff before building.

## 8. After CS50: the money goal
Separate from the CS50 deliverable. The core, contracts and test suite carry over. Before building more, talk to people who ship agents into production, and test whether the trusted-context resolver, trusted principal and decision-binding ideas matter to a buyer. Open questions to revisit: whether ALPE is a product, a reference spec, or a portfolio piece, and how it differs from existing MCP policy proxies.
