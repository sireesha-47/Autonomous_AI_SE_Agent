from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.planner_agent import PlannerAgent
from agents.coding_agent import CodingAgent
from agents.repo_agent import RepoAgent
from agents.reviewer_agent import ReviewerAgent


planner_agent = PlannerAgent()
coding_agent = CodingAgent()
repo_agent = RepoAgent()
reviewer_agent = ReviewerAgent()


class AgentState(TypedDict):

    prompt: str
    repo_url: str

    decision: str
    generated_code: str

    feedback: str
    approved: bool


# ---------------- PLANNER ---------------- #

def planner_node(state: AgentState):

    decision = planner_agent.decide(
        state["prompt"]
    )

    return {
        "decision": decision
    }


# ---------------- ROUTER ---------------- #

def route_decision(state: AgentState):

    if state["decision"] == "repo":
        return "repo"

    return "coding"


# ---------------- REPO AGENT ---------------- #

def repo_node(state: AgentState):

    repo_analysis = repo_agent.analyze_repository(
        state["repo_url"]
    )

    enhanced_prompt = f"""
Repository Context:
{repo_analysis}

User Request:
{state['prompt']}
"""

    generated_code = coding_agent.generate_code(
        enhanced_prompt
    )

    return {
        "generated_code": generated_code
    }


# ---------------- CODING AGENT ---------------- #

def coding_node(state: AgentState):

    generated_code = coding_agent.generate_code(
        state["prompt"]
    )

    return {
        "generated_code": generated_code
    }


# ---------------- REVIEWER ---------------- #

def reviewer_node(state: AgentState):

    reviewed_code = reviewer_agent.review(
        state["generated_code"]
    )

    return {
        "generated_code": reviewed_code
    }


# ---------------- FEEDBACK ---------------- #

def feedback_node(state: AgentState):

    if state["approved"]:
        return state

    regenerated_prompt = f"""
Original Request:
{state['prompt']}

User Feedback:
{state['feedback']}

Regenerate entire solution properly.
"""

    regenerated_code = coding_agent.generate_code(
        regenerated_prompt
    )

    return {
        "generated_code": regenerated_code
    }


# ---------------- BUILD GRAPH ---------------- #

graph = StateGraph(AgentState)

graph.add_node("planner", planner_node)
graph.add_node("repo", repo_node)
graph.add_node("coding", coding_node)
graph.add_node("reviewer", reviewer_node)
graph.add_node("feedback_handler", feedback_node)

graph.set_entry_point("planner")

graph.add_conditional_edges(
    "planner",
    route_decision,
    {
        "repo": "repo",
        "coding": "coding"
    }
)

graph.add_edge("repo", "reviewer")
graph.add_edge("coding", "reviewer")
graph.add_edge("reviewer", "feedback_handler")
graph.add_edge("feedback_handler", END)

workflow = graph.compile()