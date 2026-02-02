from datetime import datetime
from typing import Dict, Any
import uuid


def ingest_failure(
    run_id: str,
    pipeline_name: str,
    error_code: str | None,
    error_message: str | None,
) -> Dict[str, Any]:
    """
    INGEST phase.

    Responsibilities:
    - Construct a canonical execution context
    - Enrich raw trigger data with metadata
    - Prepare data for THINK / ACT / LEARN stages

    No external API calls are made here.
    """

    ingestion_timestamp = datetime.utcnow().isoformat()

    context: Dict[str, Any] = {
        # ---- Metadata ----
        "metadata": {
            "context_id": str(uuid.uuid4()),
            "ingestion_time_utc": ingestion_timestamp,
            "source": "adf_pipeline_failure",
            "agent_version": "0.2.0",
        },

        # ---- Pipeline execution details ----
        "pipeline": {
            "name": pipeline_name,
            "run_id": run_id,
        },

        # ---- Error information ----
        "error": {
            "code": error_code,
            "message": error_message,
        },

        # ---- Execution status ----
        "execution": {
            "status": "failed"
        },
    }

    return context
