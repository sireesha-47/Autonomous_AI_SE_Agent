from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import PlainTextResponse

from agents.coding_agent import CodingAgent
from agents.repo_agent import RepoAgent
from workflows.workflow import workflow


app = FastAPI()

agent = CodingAgent()

repo_agent = RepoAgent()


class PromptRequest(BaseModel):
    prompt: str


class RepoRequest(BaseModel):
    repo_url: str

class WorkflowRequest(BaseModel):

    prompt: str
    repo_url: str = ""
    feedback: str = ""
    approved: bool = True


@app.get("/")
def home():

    return {
        "message": "AI Software Engineering Agent Running"
    }


# ---------------- CODING AGENT ---------------- #

@app.post("/generate", response_class=PlainTextResponse)
def generate_code(request: PromptRequest):

    response = agent.generate_code(request.prompt)

    return response


# ---------------- REPOSITORY AGENT ---------------- #

@app.post("/analyze-repo", response_class=PlainTextResponse)
def analyze_repo(request: RepoRequest):

    response = repo_agent.analyze_repository(
        request.repo_url
    )

    return response


@app.post("/workflow", response_class=PlainTextResponse)
def run_workflow(request: WorkflowRequest):

    result = workflow.invoke({

        "prompt": request.prompt,

        "repo_url": request.repo_url,

        "feedback": request.feedback,

        "approved": request.approved
    })

    return result["generated_code"]