"""
test_utils.py — utils.py 및 RecurringTask 단위 테스트
"""

import pytest
import os
from todo_manager.core import Task
from todo_manager.subclass import RecurringTask
from todo_manager.utils import (
    save_tasks_to_json,
    load_tasks_from_json,
    filter_by_priority,
    filter_by_tag,
    get_incomplete_tasks,
)


# ───────────────────────────────────────────
# RecurringTask 테스트
# ───────────────────────────────────────────

def test_recurring_task_inherits_title():
    """RecurringTask가 부모 Task의 title 속성을 올바르게 상속하는지 확인."""
    rt = RecurringTask("매일 운동", "2025-12-31", "high", ["건강"], "daily")
    assert rt.title == "매일 운동"
    assert rt.interval == "daily"


def test_recurring_task_get_interval_korean():
    """get_interval_korean()이 올바른 한국어를 반환하는지 확인."""
    rt = RecurringTask("청소", "2025-12-01", interval="weekly")
    assert rt.get_interval_korean() == "매주"


def test_recurring_task_invalid_interval_raises_error():
    """잘못된 반복 주기를 입력하면 ValueError가 발생하는지 확인."""
    with pytest.raises(ValueError):
        RecurringTask("운동", "2025-12-01", interval="yearly")


# ───────────────────────────────────────────
# 필터링 함수 테스트
# ───────────────────────────────────────────

def test_filter_by_priority_returns_correct_tasks():
    """filter_by_priority()가 올바른 우선순위의 Task만 반환하는지 확인."""
    tasks = [
        Task("A", "2025-01-01", "high"),
        Task("B", "2025-01-01", "low"),
        Task("C", "2025-01-01", "high"),
    ]
    result = filter_by_priority(tasks, "high")
    assert len(result) == 2


def test_filter_by_tag_returns_correct_tasks():
    """filter_by_tag()가 올바른 태그의 Task만 반환하는지 확인."""
    tasks = [
        Task("공부", "2025-01-01", tags=["학교"]),
        Task("운동", "2025-01-01", tags=["건강"]),
    ]
    result = filter_by_tag(tasks, "학교")
    assert len(result) == 1
    assert result[0].title == "공부"


def test_get_incomplete_tasks_excludes_done():
    """get_incomplete_tasks()가 완료된 Task를 제외하는지 확인."""
    t1 = Task("미완료", "2025-01-01")
    t2 = Task("완료", "2025-01-01")
    t2.complete()
    result = get_incomplete_tasks([t1, t2])
    assert len(result) == 1
    assert result[0].title == "미완료"


# ───────────────────────────────────────────
# JSON 저장/불러오기 테스트
# ───────────────────────────────────────────

def test_save_and_load_json(tmp_path):
    """JSON 저장 후 불러오면 동일한 데이터인지 확인."""
    filepath = tmp_path / "tasks.json"
    tasks = [
        Task("과제", "2025-12-31", "high", ["학교"]),
        RecurringTask("운동", "2025-12-31", "medium", ["건강"], "daily"),
    ]
    save_tasks_to_json(tasks, str(filepath))
    loaded = load_tasks_from_json(str(filepath))

    assert len(loaded) == 2
    assert loaded[0].title == "과제"
    assert isinstance(loaded[1], RecurringTask)
    assert loaded[1].interval == "daily"


def test_filter_by_priority_empty_result():
    """해당 우선순위 Task가 없으면 빈 리스트를 반환하는지 확인 (엣지 케이스)."""
    tasks = [Task("A", "2025-01-01", "low")]
    result = filter_by_priority(tasks, "high")
    assert result == []
