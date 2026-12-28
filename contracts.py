# AI-assisted: generated with ChatGPT Codex, reviewed and modified by me.

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class ToolInvocation:
    invocation_id: str
    tool_name: str
    tool_arguments: dict[str, Any]
    timestamp: str
    source: dict[str, Any]
    session_id: str | None = None
    conversation_id: str | None = None
    agent_id: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Principal:
    principal_id: str
    principal_type: str
    attributes: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Action:
    tool_name: str
    operation: str | None = None


@dataclass(frozen=True)
class PolicyRequest:
    request_id: str
    principal: Principal
    action: Action
    arguments: dict[str, Any]
    timestamp: str
    resource: dict[str, Any] | None = None
    context: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PolicyDecision:
    decision_id: str
    decision: str
    reason_code: str
    explanation: str
    policy_id: str
    request_id: str | None = None
    decision_timestamp: str | None = None
    policy_version: str | None = None
    obligations: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


# PDP reason codes
ALLOW_LOOKUP = "ALLOW_LOOKUP"
ALLOW_REFUND_WITHIN_LIMIT = "ALLOW_REFUND_WITHIN_LIMIT"
DENY_ORDER_NOT_FOUND = "DENY_ORDER_NOT_FOUND"
DENY_ORDER_NOT_OWNED = "DENY_ORDER_NOT_OWNED"
DENY_ORDER_NOT_ELIGIBLE = "DENY_ORDER_NOT_ELIGIBLE"
DENY_AMOUNT_EXCEEDS_LIMIT = "DENY_AMOUNT_EXCEEDS_LIMIT"

# Validation failure codes
VALIDATION_MISSING_FIELD = "VALIDATION_MISSING_FIELD"
VALIDATION_UNKNOWN_TOOL = "VALIDATION_UNKNOWN_TOOL"
VALIDATION_BAD_ARGUMENT = "VALIDATION_BAD_ARGUMENT"

# Other failure codes
CONTEXT_RESOLUTION_ERROR = "CONTEXT_RESOLUTION_ERROR"
PDP_EVALUATION_ERROR = "PDP_EVALUATION_ERROR"
PDP_DECISION_INVALID = "PDP_DECISION_INVALID"
PDP_DECISION_MISMATCHED = "PDP_DECISION_MISMATCHED"
EXECUTION_ERROR = "EXECUTION_ERROR"

# Audit outcomes
VALIDATION_FAILURE = "VALIDATION_FAILURE"
CONTEXT_RESOLUTION_FAILURE = "CONTEXT_RESOLUTION_FAILURE"
PDP_EVALUATION_FAILURE = "PDP_EVALUATION_FAILURE"
POLICY_DENY = "POLICY_DENY"
EXECUTION_SUCCESS = "EXECUTION_SUCCESS"
EXECUTION_FAILURE = "EXECUTION_FAILURE"
