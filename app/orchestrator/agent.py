from app.agents.ingestion import ingest_failure
from app.agents.processing import think
from app.agents.storage import act
from app.agents.learning import learn


def run_agent(
    run_id: str,
    pipeline_name: str,
    error_code: str | None,
    error_message: str | None,
):
    """
    Central agentic control flow.
    Runs exactly once per trigger.
    """

    context = ingest_failure(
        run_id=run_id,
        pipeline_name=pipeline_name,
        error_code=error_code,
        error_message=error_message,
    )
    # THINK
    decision = think(context)

    outcome = act(decision, context)


    learn(context, decision, outcome)


