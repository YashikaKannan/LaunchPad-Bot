import types

from agents.coordinator_agent import CoordinatorAgent


def test_career_and_document_routing_for_resume_and_interview(monkeypatch):
    agent = CoordinatorAgent()

    monkeypatch.setattr("agents.coordinator_agent.generate_response", lambda **kwargs: "")

    classification = agent.classify_intent(
        "I have a Cognizant interview in 3 weeks. Here is my resume. Create a preparation roadmap."
    )

    assert classification["agents"] == ["Document", "Career", "Learning", "Productivity"]
    assert classification["requires_file"] is True
