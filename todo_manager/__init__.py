"""
todo_manager 패키지

할 일을 추가·완료·저장·불러오기·필터링할 수 있는 패키지입니다.

사용 예시:
    >>> from todo_manager import Task, RecurringTask
    >>> t = Task("과제 제출", "2025-12-31", "high", ["학교"])
    >>> print(t)
    ⬜ [HIGH] 과제 제출 (마감: 2025-12-31, 태그: 학교)
"""

from todo_manager.core import Task
from todo_manager.subclass import RecurringTask
from todo_manager.utils import (
    save_tasks_to_json,
    load_tasks_from_json,
    filter_by_priority,
    filter_by_tag,
    get_incomplete_tasks,
    print_task_list,
)

__all__ = [
    "Task",
    "RecurringTask",
    "save_tasks_to_json",
    "load_tasks_from_json",
    "filter_by_priority",
    "filter_by_tag",
    "get_incomplete_tasks",
    "print_task_list",
]
