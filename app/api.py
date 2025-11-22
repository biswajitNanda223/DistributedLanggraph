from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from workflows.research_workflow import workflow
import traceback
import asyncio
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Distributed LangGraph API")

class RunRequest(BaseModel):
    topic: str

@app.post("/run")
async def run_workflow(req: RunRequest):
    try:
        logger.info(f"Received workflow request for topic: {req.topic}")

        # Offload synchronous workflow.invoke to a thread to avoid blocking
        result = await asyncio.to_thread(workflow.invoke, {"topic": req.topic})

        # Validate and extract final_post
        final_post = result.get("final_post", result) if isinstance(result, dict) else str(result)

        logger.info("Workflow completed successfully")

        return {
            "status": "success",
            "final_post": final_post
        }
    except Exception:
        error_detail = traceback.format_exc()
        logger.error(f"Workflow failed: {error_detail}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

@app.get("/health")
def health():
    return {"status": "ok"}
