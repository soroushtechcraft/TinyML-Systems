import tempfile

from tinyml.experiment import ExperimentTracker


def test_start_log_end() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tracker = ExperimentTracker(tmp)
        run = tracker.start_run("demo", params={"lr": 0.01})
        tracker.log_metric("accuracy", 0.91)
        tracker.log_metrics({"loss": 0.12})
        finished = tracker.end_run()
        assert finished.metrics["accuracy"] == 0.91
        assert finished.metrics["loss"] == 0.12
        assert finished.finished_at is not None

        runs = tracker.list_runs("demo")
        assert len(runs) == 1
        assert runs[0].run_id == run.run_id
