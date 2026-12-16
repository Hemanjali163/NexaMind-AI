
import pytest
from backend.agents import run_agent
from backend.memory import ConversationMemory


# Test 1: Answer accuracy
def test_answer_accuracy():
    result = run_agent(
        "How many paid leaves do employees get?"
    )

    assert "18" in result["answer"]


# Test 2: Source retrieval
def test_source_retrieval():
    result = run_agent(
        "How many sick leaves do employees get?"
    )

    assert "12" in result["answer"]
    assert any(
        "HR_Policy.txt" in str(source)
        for source in result["sources"]
    )


# Test 3: Question agent
def test_question_agent():
    result = run_agent(
        "What is the employee notice period?"
    )

    assert result["intent"].lower() == "question"
    assert "60" in result["answer"]


# Test 4: Summary agent
def test_summary_agent():
    result = run_agent(
        "Summarize the HR policy."
    )

    assert result["intent"].lower() == "summary"
    assert len(result["answer"].strip()) > 0


# Test 5: Comparison agent
def test_comparison_agent():
    result = run_agent(
        "Compare paid leaves and sick leaves."
    )

    assert result["intent"].lower() == "comparison"
    assert "18" in result["answer"]
    assert "12" in result["answer"]


# Test 6: Conversational memory
def test_conversational_memory():
    memory = ConversationMemory()

    run_agent(
        "How many paid leaves do employees get?",
        memory
    )

    result = run_agent(
        "Can I carry them forward?",
        memory
    )

    assert "10" in result["answer"]


# Test 7: Hallucination handling
def test_hallucination_handling():
    result = run_agent(
        "Who is the CEO of the company?"
    )

    answer = result["answer"].lower()

    expected_phrases = [
        "could not find",
        "cannot find",
        "not available",
        "not provided",
        "not mentioned",
        "not contain",
        "not specified",
        "no information",
        "not found"
    ]

    assert any(
        phrase in answer
        for phrase in expected_phrases
    )
