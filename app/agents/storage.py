from typing import Dict, Any


def act(decision: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
    """
    ACT phase.

    Responsibilities:
    - Execute the action recommended by THINK
    - Return a structured outcome
    - Perform NO decision-making

    This implementation is SAFE and NON-DESTRUCTIVE.
    """

    decision_type = decision.get("decision_type")
    action = decision.get("recommended_action")
    confidence = decision.get("confidence", 0)

    # -------------------------------
    # Auto-fix actions (simulated)
    # -------------------------------
    if decision_type == "auto_fix":
        return _auto_fix(action, context, confidence)

    # -------------------------------
    # Escalation actions
    # -------------------------------
    if decision_type == "escalate":
        return _escalate(action, context, confidence)

    # -------------------------------
    # Ignore / no-op
    # -------------------------------
    return {
        "status": "no_action",
        "reason": "Decision type not actionable",
        "confidence": confidence
    }


def _auto_fix(action: str, context: Dict[str, Any], confidence: float) -> Dict[str, Any]:
    """
    Simulate auto-fix execution.
    """

    # NOTE: No real Azure calls yet
    return {
        "status": "simulated_success",
        "action": action,
        "pipeline": context["pipeline"]["name"],
        "run_id": context["pipeline"]["run_id"],
        "confidence": confidence,
        "message": "Auto-fix simulated (no real execution yet)"
    }


def _escalate(action: str, context: Dict[str, Any], confidence: float) -> Dict[str, Any]:
    """
    Simulate escalation.
    """

    return {
        "status": "escalated",
        "action": action,
        "pipeline": context["pipeline"]["name"],
        "run_id": context["pipeline"]["run_id"],
        "confidence": confidence,
        "message": "Issue escalated for manual intervention"
    }
