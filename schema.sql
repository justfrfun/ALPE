-- AI-assisted: generated with ChatGPT Codex, reviewed and modified by me.

CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL REFERENCES customers(customer_id),
    status TEXT NOT NULL,
    total_cents INTEGER NOT NULL,
    refund_eligible INTEGER NOT NULL CHECK (refund_eligible IN (0, 1)),
    refund_state TEXT NOT NULL DEFAULT 'none'
        CHECK (refund_state IN ('none', 'refunded'))
);

CREATE TABLE IF NOT EXISTS refunds (
    refund_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT REFERENCES orders(order_id),
    amount_cents INTEGER NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_records (
    audit_id TEXT PRIMARY KEY,
    received_at TEXT NOT NULL,
    raw_invocation_json TEXT,
    invocation_id TEXT,
    tool_name TEXT,
    request_id TEXT,
    decision_id TEXT,
    policy_request_json TEXT,
    policy_decision_json TEXT,
    validation_stage TEXT NOT NULL
        CHECK (validation_stage IN ('passed', 'failed', 'not_reached')),
    resolution_stage TEXT NOT NULL
        CHECK (resolution_stage IN ('passed', 'failed', 'not_reached')),
    policy_stage TEXT NOT NULL
        CHECK (policy_stage IN ('passed', 'failed', 'not_reached')),
    execution_stage TEXT NOT NULL
        CHECK (execution_stage IN ('succeeded', 'failed', 'not_attempted')),
    outcome TEXT NOT NULL
        CHECK (outcome IN (
            'VALIDATION_FAILURE',
            'CONTEXT_RESOLUTION_FAILURE',
            'PDP_EVALUATION_FAILURE',
            'POLICY_DENY',
            'EXECUTION_SUCCESS',
            'EXECUTION_FAILURE'
        )),
    failure_code TEXT,
    reason_code TEXT,
    explanation TEXT NOT NULL,
    execution_result_json TEXT,
    CHECK (validation_stage = 'passed' OR policy_request_json IS NULL),
    CHECK (policy_stage = 'passed' OR execution_stage = 'not_attempted'),
    CHECK (outcome != 'POLICY_DENY' OR execution_stage = 'not_attempted')
);
