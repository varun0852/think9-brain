from src.agent import Think9Agent


INDEX_PATH = "vectorstore/faiss.index"
METADATA_PATH = "vectorstore/metadata.pkl"


def get_agent():
    return Think9Agent(
        index_path=INDEX_PATH,
        metadata_path=METADATA_PATH,
    )


def test_agent_answers_vendor_question():
    agent = get_agent()

    result = agent.answer(
        "Why did Think9 choose Vendor Y?"
    )

    answer = result["answer"].lower()

    assert "vendor y" in answer
    assert "minimum order" in answer or "lead time" in answer


def test_agent_answers_sop_question():
    agent = get_agent()

    result = agent.answer(
        "What does the product launch SOP require?"
    )

    answer = result["answer"].lower()

    assert "market validation" in answer
    assert "supplier" in answer


def test_agent_rejects_unknown_information():
    agent = get_agent()

    result = agent.answer(
        "What was the company's decision about hiring 500 engineers?"
    )

    answer = result["answer"].lower()

    assert (
        "couldn't find" in answer
        or "not found" in answer
        or "not available" in answer
    )

    assert result["sources"] == []