from fastapi import FastAPI
from pydantic import BaseModel
from app.orchestrator.agent import run_agent

app = FastAPI(
    title="Agentic ADF Ops",
    description="Trigger-based Agentic AI for Azure Data Factory failures",
    version="0.1.0"
)

# ---- Trigger Contract ----
class ADFAlertPayload(BaseModel):
    status: str
    pipelineName: str
    runId: str
    errorCode: str | None = None
    errorMessage: str | None = None


@app.post("/trigger")
def trigger_agent(payload: ADFAlertPayload):
    """
    Triggered ONLY by Azure Monitor Action Group.
    """

    if payload.status.lower() != "failed":
        return {
            "decision": "ignored",
            "reason": "Pipeline did not fail"
        }

    run_agent(
        run_id=payload.runId,
        pipeline_name=payload.pipelineName,
        error_code=payload.errorCode,
        error_message=payload.errorMessage,
    )

    return {
        "decision": "agent_invoked",
        "pipeline": payload.pipelineName,
        "runId": payload.runId
    }
