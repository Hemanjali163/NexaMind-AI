from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from backend.rag_pipeline import get_llm
from backend.rag_pipeline import generate_answer
from backend.rag_pipeline import extract_text
from backend.memory import ConversationMemory


class AgentState(TypedDict, total=False):
    question: str
    intent: str
    answer: str
    sources: list[str]
    memory: ConversationMemory


def router_agent(state):
    llm = get_llm()

    prompt = f"""
Classify the following user request.

Available categories:
- question: General questions about company policies
- summary: Summarizing documents or policies
- comparison: Comparing policies or information

Return only one category:
question, summary, or comparison.

User request:
{state["question"]}
"""

    response = llm.invoke(prompt)

    intent = extract_text(response).strip().lower()

    if intent not in [
        "question",
        "summary",
        "comparison"
    ]:
        intent = "question"

    return {"intent": intent}


def question_agent(state):
    result = generate_answer(
        state["question"],
        state.get("memory")
    )

    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }


def summary_agent(state):
    question = (
        "Provide a clear and structured summary "
        "based on the available documents: "
        + state["question"]
    )

    result = generate_answer(
        question,
        state.get("memory")
    )

    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }


def comparison_agent(state):
    question = (
        "Compare the requested information using "
        "the available documents. Explain the "
        "similarities and differences clearly: "
        + state["question"]
    )

    result = generate_answer(
        question,
        state.get("memory")
    )

    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }


def select_agent(state):
    return state["intent"]


def build_agent_graph():

    workflow = StateGraph(AgentState)

    workflow.add_node("router", router_agent)

    workflow.add_node(
        "question_agent", question_agent
    )

    workflow.add_node(
        "summary_agent", summary_agent
    )

    workflow.add_node(
        "comparison_agent", comparison_agent
    )

    workflow.add_edge(START, "router")

    workflow.add_conditional_edges(
        "router",
        select_agent,
        {
            "question": "question_agent",
            "summary": "summary_agent",
            "comparison": "comparison_agent"
        }
    )

    workflow.add_edge("question_agent", END)
    workflow.add_edge("summary_agent", END)
    workflow.add_edge("comparison_agent", END)

    return workflow.compile()


agent_graph = build_agent_graph()


def run_agent(question, memory=None):

    state = {"question": question}

    if memory is not None:
        state["memory"] = memory

    result = agent_graph.invoke(state)

    return {
        "intent": result["intent"],
        "answer": result["answer"],
        "sources": result["sources"]
    }
