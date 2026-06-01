"""
core.py — Task 부모 클래스 정의 모듈

할 일(Task)의 공통 속성과 기능을 담당합니다.
"""

import json
import csv
from datetime import date


# 우선순위 상수 (매직 넘버 방지)
PRIORITY_HIGH = "high"
PRIORITY_MEDIUM = "medium"
PRIORITY_LOW = "low"
VALID_PRIORITIES = [PRIORITY_HIGH, PRIORITY_MEDIUM, PRIORITY_LOW]


class Task:
    """할 일을 나타내는 부모 클래스.

    모든 할 일 항목의 공통 속성(제목, 마감일, 우선순위, 태그, 완료 여부)을
    관리합니다.

    :ivar title: 할 일 제목
    :ivar due_date: 마감일 (YYYY-MM-DD 형식 문자열)
    :ivar priority: 우선순위 ('high', 'medium', 'low')
    :ivar tags: 태그 리스트
    :ivar done: 완료 여부 (True/False)

    >>> t = Task("과제 제출", "2025-12-31", "high", ["학교"])
    >>> t.title
    '과제 제출'
    >>> t.done
    False
    """

    def __init__(self, title, due_date, priority="medium", tags=None):
        """Task 객체를 초기화한다.

        :param title: 할 일 제목 (문자열)
        :param due_date: 마감일 (YYYY-MM-DD 형식 문자열)
        :param priority: 우선순위 ('high', 'medium', 'low'), 기본값 'medium'
        :param tags: 태그 리스트, 기본값 빈 리스트
        """
        self.title = title
        self.due_date = due_date
        self.priority = self._validate_priority(priority)
        self.tags = tags if tags is not None else []
        self.done = False

    def _validate_priority(self, priority):
        """우선순위 값이 올바른지 검증하는 비공개 메서드.

        :param priority: 검증할 우선순위 문자열
        :return: 유효한 우선순위 문자열
        :raises ValueError: 유효하지 않은 우선순위일 경우
        """
        if priority not in VALID_PRIORITIES:
            raise ValueError(
                f"우선순위는 {VALID_PRIORITIES} 중 하나여야 합니다. "
                f"입력값: '{priority}'"
            )
        return priority

    def complete(self):
        """할 일을 완료 상태로 변경한다.

        :return: None

        >>> t = Task("운동하기", "2025-12-01", "low")
        >>> t.complete()
        >>> t.done
        True
        """
        self.done = True

    def to_dict(self):
        """Task 객체를 딕셔너리로 변환한다. (저장용)

        :return: Task 정보를 담은 딕셔너리

        >>> t = Task("독서", "2025-11-01", "medium", ["취미"])
        >>> d = t.to_dict()
        >>> d["title"]
        '독서'
        """
        return {
            "type": "task",
            "title": self.title,
            "due_date": self.due_date,
            "priority": self.priority,
            "tags": self.tags,
            "done": self.done,
        }

    def __str__(self):
        """Task 객체를 사람이 읽기 좋은 문자열로 반환한다.

        :return: 할 일 정보 문자열
        """
        status = "✅" if self.done else "⬜"
        tag_str = ", ".join(self.tags) if self.tags else "없음"
        return (
            f"{status} [{self.priority.upper()}] {self.title} "
            f"(마감: {self.due_date}, 태그: {tag_str})"
        )
