"""
test_core.py — Task 클래스 단위 테스트

정상 케이스 5개 + 엣지 케이스 3개 이상 포함
"""

import pytest
from todo_manager.core import Task


# ───────────────────────────────────────────
# 정상 케이스 (Normal Cases)
# ───────────────────────────────────────────

def test_task_creation_basic():
    """Task가 올바른 기본값으로 생성되는지 확인."""
    t = Task("운동하기", "2025-12-01", "high", ["건강"])
    assert t.title == "운동하기"
    assert t.due_date == "2025-12-01"
    assert t.priority == "high"
    assert t.tags == ["건강"]
    assert t.done is False


def test_task_default_priority():
    """우선순위를 지정하지 않으면 'medium'이 기본값인지 확인."""
    t = Task("독서", "2025-12-01")
    assert t.priority == "medium"


def test_task_default_tags_empty_list():
    """태그를 지정하지 않으면 빈 리스트가 기본값인지 확인."""
    t = Task("공부", "2025-12-01")
    assert t.tags == []


def test_task_complete_changes_done_to_true():
    """complete() 호출 후 done이 True로 바뀌는지 확인."""
    t = Task("청소", "2025-12-01", "low")
    t.complete()
    assert t.done is True


def test_task_to_dict_contains_all_keys():
    """to_dict()가 필요한 모든 키를 포함하는지 확인."""
    t = Task("과제", "2025-12-31", "high", ["학교"])
    d = t.to_dict()
    assert "title" in d
    assert "due_date" in d
    assert "priority" in d
    assert "tags" in d
    assert "done" in d
    assert "type" in d


# ───────────────────────────────────────────
# 엣지 케이스 (Edge Cases)
# ───────────────────────────────────────────

def test_task_invalid_priority_raises_error():
    """잘못된 우선순위를 입력하면 ValueError가 발생하는지 확인."""
    with pytest.raises(ValueError):
        Task("테스트", "2025-12-01", priority="urgent")


def test_task_empty_title():
    """제목이 빈 문자열이어도 Task가 생성되는지 확인."""
    t = Task("", "2025-12-01")
    assert t.title == ""


def test_task_multiple_tags():
    """태그를 여러 개 넣었을 때 정상적으로 저장되는지 확인."""
    t = Task("여행 계획", "2025-12-01", tags=["여행", "취미", "개인"])
    assert len(t.tags) == 3
    assert "여행" in t.tags
