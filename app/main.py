from fastapi import FastAPI, Request, HTTPException
from app.orchestrator.agent import run_agent


app = FastAPI(
    title="Agentic ADF Ops",
    description="Trigger-based Agentic AI for Azure Data Factory failures",
    version="0.2.0"
)

def normalize_payload(payload: dict) -> dict:
    """
    Normalize different incoming payload formats into a canonical schema.

    Supported formats:
    1. Standard webhook JSON
    2. Table / Log Analytics row-style JSON
    """


    if "status" in payload and "pipelineName" in payload and "runId" in payload:
        return {
            "status": payload["status"],
            "pipelineName": payload["pipelineName"],
            "runId": payload["runId"],
            "errorCode": payload.get("errorCode"),
            "errorMessage": payload.get("errorMessage"),
        }


    if (
        "Execution_Status" in payload
        and "Pipeline_Name" in payload
        and "RunID" in payload
    ):
        return {
            "status": payload["Execution_Status"],
            "pipelineName": payload["Pipeline_Name"],
            "runId": payload["RunID"],
            "errorCode": payload.get("ErrorMessage"),
            "errorMessage": payload.get("ErrorDetails"),
        }

    # ---- Unsupported format ----
    raise ValueError("Unsupported payload format received")



@app.post("/trigger")
async def trigger_agent(request: Request):
    """
    Single trigger endpoint for the Agentic AI.

    This endpoint:
    - Accepts multiple upstream payload formats
    - Normalizes them into a canonical schema
    - Triggers the agent ONLY on failures
    """

    try:
        raw_payload = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    try:
        normalized = normalize_payload(raw_payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # Ignore non-failure events
    if normalized["status"].lower() != "failed":
        return {
            "decision": "ignored",
            "reason": "Pipeline did not fail"
        }


    run_agent(
        run_id=normalized["runId"],
        pipeline_name=normalized["pipelineName"],
        error_code=normalized.get("errorCode"),
        error_message=normalized.get("errorMessage"),
    )

    return {
        "decision": "agent_invoked",
        "pipeline": normalized["pipelineName"],
        "runId": normalized["runId"]
    }
