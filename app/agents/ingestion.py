def ingest_failure(
    run_id: str,
    pipeline_name: str,
    error_code: str | None,
    error_message: str | None,
) -> dict:
    """
    INGEST phase (stub).
    Normalizes trigger payload into internal context.
    """

    return {
        "pipeline": {
            "name": pipeline_name,
            "run_id": run_id
        },
        "error": {
            "code": error_code,
            "message": error_message
        },
        "status": "failed"
    }
