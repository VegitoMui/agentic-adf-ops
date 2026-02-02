from typing import Dict, Any


def think(context: Dict[str, Any]) -> Dict[str, Any]:
    """
    THINK phase.

    Responsibilities:
    - Analyze the failure context
    - Classify the failure
    - Decide next best action
    - Provide confidence and reasoning

    This function is deterministic (rule-based).
    """

    error_code = context.get("error", {}).get("code")
    error_message = context.get("error", {}).get("message", "")

    # -------------------------------
    # Rule 1: Credential / auth issues
    # -------------------------------
    if error_code and "auth" in error_code.lower():
        return _decision(
            decision_type="auto_fix",
            recommended_action="rotate_credentials_and_rerun",
            confidence=0.9,
            reason="Authentication-related error detected"
        )

    if error_message and "auth" in error_message.lower():
        return _decision(
            decision_type="auto_fix",
            recommended_action="rotate_credentials_and_rerun",
            confidence=0.9,
            reason="Authentication failure inferred from error message"
        )

    # -------------------------------
    # Rule 2: Attribute / schema errors
    # -------------------------------
    if error_code and "attribute" in error_code.lower():
        return _decision(
            decision_type="escalate",
            recommended_action="notify_data_engineer",
            confidence=0.85,
            reason="Schema or attribute mismatch detected"
        )

    if error_message and "attribute" in error_message.lower():
        return _decision(
            decision_type="escalate",
            recommended_action="notify_data_engineer",
            confidence=0.85,
            reason="Schema mismatch inferred from error message"
        )

    # -------------------------------
    # Rule 3: Unknown failures
    # -------------------------------
    return _decision(
        decision_type="escalate",
        recommended_action="manual_investigation",
        confidence=0.4,
        reason="Failure pattern not recognized"
    )


def _decision(
    decision_type: str,
    recommended_action: str,
    confidence: float,
    reason: str,
) -> Dict[str, Any]:
    """
    Standard decision object constructor.
    """

    return {
        "decision_type": decision_type,
        "recommended_action": recommended_action,
        "confidence": confidence,
        "reason": reason,
    }
