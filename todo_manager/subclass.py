"""
subclass.py — RecurringTask 자식 클래스 정의 모듈

반복되는 할 일을 관리하는 Task의 자식 클래스를 담당합니다.
"""

from todo_manager.core import Task


# 반복 주기 상수
REPEAT_DAILY = "daily"
REPEAT_WEEKLY = "weekly"
REPEAT_MONTHLY = "monthly"
VALID_INTERVALS = [REPEAT_DAILY, REPEAT_WEEKLY, REPEAT_MONTHLY]


class RecurringTask(Task):
    """반복되는 할 일을 나타내는 자식 클래스.

    Task 클래스를 상속받아 반복 주기(interval) 속성을 추가합니다.
    예: 매일 운동, 매주 청소 등

    :ivar interval: 반복 주기 ('daily', 'weekly', 'monthly')

    >>> rt = RecurringTask("매일 운동", "2025-12-31", "high", ["건강"], "daily")
    >>> rt.interval
    'daily'
    >>> rt.title
    '매일 운동'
    """

    def __init__(self, title, due_date, priority="medium", tags=None,
                 interval="weekly"):
        """RecurringTask 객체를 초기화한다.

        부모 클래스(Task)의 __init__을 super()로 호출하고,
        반복 주기(interval)를 추가로 설정합니다.

        :param title: 할 일 제목
        :param due_date: 마감일 (YYYY-MM-DD 형식)
        :param priority: 우선순위 ('high', 'medium', 'low')
        :param tags: 태그 리스트
        :param interval: 반복 주기 ('daily', 'weekly', 'monthly')
        """
        super().__init__(title, due_date, priority, tags)
        self.interval = self._validate_interval(interval)

    def _validate_interval(self, interval):
        """반복 주기 값이 올바른지 검증하는 비공개 메서드.

        :param interval: 검증할 반복 주기 문자열
        :return: 유효한 반복 주기 문자열
        :raises ValueError: 유효하지 않은 반복 주기일 경우
        """
        if interval not in VALID_INTERVALS:
            raise ValueError(
                f"반복 주기는 {VALID_INTERVALS} 중 하나여야 합니다. "
                f"입력값: '{interval}'"
            )
        return interval

    def get_interval_korean(self):
        """반복 주기를 한국어로 반환한다.

        :return: 한국어 반복 주기 문자열

        >>> rt = RecurringTask("청소", "2025-12-01", interval="weekly")
        >>> rt.get_interval_korean()
        '매주'
        """
        korean_map = {
            REPEAT_DAILY: "매일",
            REPEAT_WEEKLY: "매주",
            REPEAT_MONTHLY: "매달",
        }
        return korean_map[self.interval]

    def to_dict(self):
        """RecurringTask 객체를 딕셔너리로 변환한다. (저장용)

        부모의 to_dict()를 활용하고 interval 정보를 추가합니다.

        :return: RecurringTask 정보를 담은 딕셔너리

        >>> rt = RecurringTask("독서", "2025-12-01", interval="daily")
        >>> d = rt.to_dict()
        >>> d["interval"]
        'daily'
        """
        data = super().to_dict()
        data["type"] = "recurring"
        data["interval"] = self.interval
        return data

    def __str__(self):
        """RecurringTask 객체를 사람이 읽기 좋은 문자열로 반환한다.

        :return: 반복 할 일 정보 문자열
        """
        base = super().__str__()
        return f"{base} [반복: {self.get_interval_korean()}]"
