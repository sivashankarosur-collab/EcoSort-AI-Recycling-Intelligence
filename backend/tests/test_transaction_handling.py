
from unittest.mock import MagicMock

import pytest

from app.services.audit_logger import create_audit_log
from app.services.usage_tracker import track_ai_usage


def test_audit_log_commits_successfully():
    db = MagicMock()

    record = create_audit_log(
        db=db,
        entity_type="AI",
        action="CLASSIFICATION",
        details="Waste classification completed"
    )

    db.add.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(record)
    db.rollback.assert_not_called()


def test_audit_log_rolls_back_on_commit_failure():
    db = MagicMock()
    db.commit.side_effect = Exception("Database commit failed")

    with pytest.raises(Exception, match="Database commit failed"):
        create_audit_log(
            db=db,
            entity_type="AI",
            action="CLASSIFICATION",
            details="Test event"
        )

    db.rollback.assert_called_once()


def test_audit_log_rejects_empty_entity_type():
    db = MagicMock()

    with pytest.raises(ValueError, match="Entity type"):
        create_audit_log(
            db=db,
            entity_type="",
            action="TEST",
            details="Test event"
        )

    db.add.assert_not_called()
    db.commit.assert_not_called()


def test_ai_usage_commits_successfully():
    db = MagicMock()

    record = track_ai_usage(
        db=db,
        provider="Groq",
        model_name="test-model",
        operation="classification",
        input_tokens=100,
        output_tokens=200,
        estimated_cost=0.0
    )

    db.add.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(record)
    db.rollback.assert_not_called()


def test_ai_usage_rolls_back_on_commit_failure():
    db = MagicMock()
    db.commit.side_effect = Exception("Database commit failed")

    with pytest.raises(Exception, match="Database commit failed"):
        track_ai_usage(
            db=db,
            provider="Gemini",
            model_name="test-model",
            operation="classification",
            input_tokens=100,
            output_tokens=200,
            estimated_cost=0.0
        )

    db.rollback.assert_called_once()


def test_ai_usage_rejects_negative_tokens():
    db = MagicMock()

    with pytest.raises(ValueError, match="Input tokens"):
        track_ai_usage(
            db=db,
            provider="Groq",
            model_name="test-model",
            operation="classification",
            input_tokens=-10,
            output_tokens=200,
            estimated_cost=0.0
        )

    db.add.assert_not_called()
    db.commit.assert_not_called()


@pytest.mark.parametrize("operation", ["", "   ", None, 123])
def test_ai_usage_rejects_invalid_operation(operation):
    db = MagicMock()

    with pytest.raises(ValueError, match="Operation"):
        track_ai_usage(
            db=db,
            provider="Groq",
            model_name="test-model",
            operation=operation,
            input_tokens=100,
            output_tokens=200
        )

    db.add.assert_not_called()
    db.commit.assert_not_called()


@pytest.mark.parametrize(
    "field,value,error_message",
    [
        ("provider", None, "Provider name"),
        ("provider", 123, "Provider name"),
        ("model_name", None, "Model name"),
        ("model_name", 123, "Model name"),
    ]
)
def test_ai_usage_rejects_invalid_provider_and_model(
    field, value, error_message
):
    db = MagicMock()

    arguments = {
        "db": db,
        "provider": "Groq",
        "model_name": "test-model",
        "operation": "classification",
        "input_tokens": 100,
        "output_tokens": 200
    }

    arguments[field] = value

    with pytest.raises(ValueError, match=error_message):
        track_ai_usage(**arguments)

    db.add.assert_not_called()
    db.commit.assert_not_called()


@pytest.mark.parametrize(
    "field,value",
    [
        ("provider", "P" * 101),
        ("model_name", "M" * 101),
        ("operation", "O" * 101),
    ]
)
def test_ai_usage_rejects_values_exceeding_column_limits(field, value):
    db = MagicMock()

    arguments = {
        "db": db,
        "provider": "Groq",
        "model_name": "test-model",
        "operation": "classification",
        "input_tokens": 100,
        "output_tokens": 200
    }

    arguments[field] = value

    with pytest.raises(ValueError):
        track_ai_usage(**arguments)

    db.add.assert_not_called()
    db.commit.assert_not_called()
