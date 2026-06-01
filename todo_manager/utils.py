"""
utils.py — 도우미 함수 모듈

할 일 목록의 저장, 불러오기, 필터링 등
반복적으로 사용되는 유틸리티 함수들을 모아둡니다.
"""

import json
from todo_manager.core import Task
from todo_manager.subclass import RecurringTask


def save_tasks_to_json(tasks, filepath):
    """할 일 목록을 JSON 파일로 저장한다.

    :param tasks: Task 또는 RecurringTask 객체 리스트
    :param filepath: 저장할 파일 경로 (예: 'tasks.json')
    :return: None
    """
    data = [task.to_dict() for task in tasks]
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_tasks_from_json(filepath):
    """JSON 파일에서 할 일 목록을 불러온다.

    :param filepath: 불러올 파일 경로 (예: 'tasks.json')
    :return: Task 또는 RecurringTask 객체 리스트
    """
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    tasks = []
    for item in data:
        task = _dict_to_task(item)
        tasks.append(task)
    return tasks


def _dict_to_task(data):
    """딕셔너리를 Task 또는 RecurringTask 객체로 변환하는 비공개 함수.

    :param data: to_dict()로 만들어진 딕셔너리
    :return: Task 또는 RecurringTask 객체
    """
    if data["type"] == "recurring":
        task = RecurringTask(
            title=data["title"],
            due_date=data["due_date"],
            priority=data["priority"],
            tags=data["tags"],
            interval=data["interval"],
        )
    else:
        task = Task(
            title=data["title"],
            due_date=data["due_date"],
            priority=data["priority"],
            tags=data["tags"],
        )
    task.done = data["done"]
    return task


def filter_by_priority(tasks, priority):
    """우선순위로 할 일 목록을 필터링한다.

    :param tasks: Task 객체 리스트
    :param priority: 필터링할 우선순위 ('high', 'medium', 'low')
    :return: 해당 우선순위의 Task 리스트

    >>> from todo_manager.core import Task
    >>> t1 = Task("A", "2025-01-01", "high")
    >>> t2 = Task("B", "2025-01-01", "low")
    >>> tasks = [t1, t2]
    >>> result = filter_by_priority(tasks, "high")
    >>> len(result)
    1
    """
    return [task for task in tasks if task.priority == priority]


def filter_by_tag(tasks, tag):
    """태그로 할 일 목록을 필터링한다.

    :param tasks: Task 객체 리스트
    :param tag: 필터링할 태그 문자열
    :return: 해당 태그를 가진 Task 리스트

    >>> from todo_manager.core import Task
    >>> tasks = [Task("A", "2025-01-01", tags=["공부"]), Task("B", "2025-01-01")]
    >>> result = filter_by_tag(tasks, "공부")
    >>> len(result)
    1
    """
    return [task for task in tasks if tag in task.tags]


def get_incomplete_tasks(tasks):
    """완료되지 않은 할 일만 필터링한다.

    :param tasks: Task 객체 리스트
    :return: 완료되지 않은 Task 리스트

    >>> from todo_manager.core import Task
    >>> t1 = Task("A", "2025-01-01")
    >>> t2 = Task("B", "2025-01-01")
    >>> t2.complete()
    >>> result = get_incomplete_tasks([t1, t2])
    >>> len(result)
    1
    """
    return [task for task in tasks if not task.done]


def print_task_list(tasks):
    """할 일 목록을 번호와 함께 출력한다.

    :param tasks: Task 객체 리스트
    :return: None
    """
    if not tasks:
        print("할 일이 없습니다.")
        return

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
