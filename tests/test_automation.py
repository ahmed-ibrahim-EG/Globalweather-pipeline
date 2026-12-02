
from unittest.mock import Mock

from src.automation import scheduler


def test_run_stage_success():
    stage = Mock()

    result = scheduler.run_stage("Test Stage", stage)

    assert result is True
    stage.assert_called_once()


def test_run_stage_retry_success(monkeypatch):
    stage = Mock(
        side_effect=[
            Exception("Temporary error"),
            None
        ]
    )

    monkeypatch.setattr(scheduler.time, "sleep", Mock())

    result = scheduler.run_stage("Test Stage", stage)

    assert result is True
    assert stage.call_count == 2


def test_run_stage_permanent_failure(monkeypatch):
    stage = Mock(
        side_effect=Exception("Permanent error")
    )

    monkeypatch.setattr(scheduler.time, "sleep", Mock())

    result = scheduler.run_stage("Test Stage", stage)

    assert result is False
    assert stage.call_count == 3


def test_pipeline_success():
    pipeline = Mock()

    result = scheduler.run_pipeline_once(pipeline)

    assert result is True
    pipeline.assert_called_once()


def test_pipeline_failure(monkeypatch):
    pipeline = Mock(
        side_effect=Exception("ETL failed")
    )

    monkeypatch.setattr(scheduler.time, "sleep", Mock())

    result = scheduler.run_pipeline_once(pipeline)

    assert result is False
    assert pipeline.call_count == 3
