# 2026-12-08 점검 2

기준 커밋 `93bc6d3fca2227602b2693f46328799808d8dbf5`

검증 대상 · 느린 단일 전환의 분절 점수가 100으로 포화되는 오류

오류 수정 0건. 지정한 회귀 조건과 전체 검사를 통과했습니다.

GitHub에서 열린 이슈의 오류 관련 제목·라벨과 main 푸시의 최근 완료 CI 최대 100건을 조회했습니다. 이 범위의 미해결 신호는 0건입니다.

- `python3 -m pytest -q tests/test_portfolio_boundary.py` · 종료 0 · 0.3초 · 1 passed
- `python3 -m pytest -q tests/test_portfolio_flow.py` · 종료 0 · 0.3초 · 1 passed
- `python3 -m pytest -q` · 종료 0 · 0.8초 · 4 passed

## 독립 경계 조건

```python
from src.backend.scoring import fragmentation_metrics

def test_switch_boundary():
    events = [{"task_key": "a", "occurred_at": "2026-01-01T00:00:00Z"},
              {"task_key": "b", "occurred_at": "2026-01-01T00:05:00Z"}]
    assert fragmentation_metrics(events)["rapid_switch_count"] == 1
    assert fragmentation_metrics(events[:1])["fragmentation_score"] == 0
```
