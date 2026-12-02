
from unittest.mock import MagicMock

from fastapi.testclient import TestClient

from app.main import app
from app.api import ai as ai_api


def configure_test_client():
    mock_db = MagicMock()

    def override_get_db():
        yield mock_db

    app.dependency_overrides[ai_api.get_db] = override_get_db

    return mock_db


def test_classification_allowed_when_budget_available(monkeypatch):
    mock_db = configure_test_client()

    try:
        with TestClient(app) as test_client:
            monkeypatch.setattr(
                ai_api,
                "check_monthly_budget",
                lambda db, estimated_request_cost=0.0: {
                    "allowed": True,
                    "monthly_budget": 100.0,
                    "spent": 20.0,
                    "remaining": 80.0,
                    "estimated_request_cost": 0.0
                }
            )

            workflow_mock = MagicMock(
                return_value={
                    "user_input": "Plastic water bottle",
                    "verification": {
                        "verification_status": "verified",
                        "agreement_percentage": 100.0,
                        "providers_available": ["Groq", "OpenRouter"],
                        "disagreements": []
                    },
                    "final_classification": {
                        "category": "Plastic",
                        "recyclable": True
                    },
                    "safety_rules_applied": False,
                    "usage_metadata": {}
                }
            )

            monkeypatch.setattr(
                ai_api,
                "run_classification_workflow",
                workflow_mock
            )

            response = test_client.post(
                "/ai/classify",
                json={"description": "Plastic water bottle"}
            )

            assert response.status_code == 200
            assert response.json()["success"] is True
            workflow_mock.assert_called_once()

    finally:
        app.dependency_overrides.pop(ai_api.get_db, None)


def test_classification_blocked_when_budget_exhausted(monkeypatch):
    mock_db = configure_test_client()

    try:
        with TestClient(app) as test_client:
            monkeypatch.setattr(
                ai_api,
                "check_monthly_budget",
                lambda db, estimated_request_cost=0.0: {
                    "allowed": False,
                    "monthly_budget": 100.0,
                    "spent": 100.0,
                    "remaining": 0.0,
                    "estimated_request_cost": 0.0
                }
            )

            workflow_mock = MagicMock()

            monkeypatch.setattr(
                ai_api,
                "run_classification_workflow",
                workflow_mock
            )

            response = test_client.post(
                "/ai/classify",
                json={"description": "Plastic water bottle"}
            )

            assert response.status_code == 429

            assert (
                response.json()["detail"]["message"]
                == "Monthly AI budget exceeded."
            )

            workflow_mock.assert_not_called()

            recorded_actions = [
                call.args[0].action
                for call in mock_db.add.call_args_list
            ]

            assert "AI_BUDGET_EXCEEDED" in recorded_actions

    finally:
        app.dependency_overrides.pop(ai_api.get_db, None)


def test_budget_check_receives_zero_cost_for_free_tiers(monkeypatch):
    configure_test_client()

    try:
        with TestClient(app) as test_client:
            budget_mock = MagicMock(
                return_value={
                    "allowed": True,
                    "monthly_budget": 100.0,
                    "spent": 0.0,
                    "remaining": 100.0,
                    "estimated_request_cost": 0.0
                }
            )

            monkeypatch.setattr(
                ai_api,
                "check_monthly_budget",
                budget_mock
            )

            monkeypatch.setattr(
                ai_api,
                "run_classification_workflow",
                MagicMock(
                    return_value={
                        "user_input": "Plastic bottle",
                        "verification": {
                            "verification_status": "verified",
                            "agreement_percentage": 100.0,
                            "providers_available": ["Groq"],
                            "disagreements": []
                        },
                        "final_classification": None,
                        "safety_rules_applied": False,
                        "usage_metadata": {}
                    }
                )
            )

            response = test_client.post(
                "/ai/classify",
                json={"description": "Plastic bottle"}
            )

            assert response.status_code == 200
            budget_mock.assert_called_once()

            assert (
                budget_mock.call_args.kwargs["estimated_request_cost"]
                == 0.0
            )

    finally:
        app.dependency_overrides.pop(ai_api.get_db, None)
