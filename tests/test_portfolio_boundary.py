from src.backend.scoring import fragmentation_metrics

def test_slow_switch_weight():
    events = [{"task_key": k, "occurred_at": t} for k, t in
              [("a", "2026-01-01T00:00:00Z"), ("b", "2026-01-01T01:00:00Z")]]
    assert fragmentation_metrics(events)["fragmentation_score"] == 70.0, "daily-regression"
