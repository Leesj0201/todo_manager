# todo_manager

우선순위·기한·태그로 할 일을 관리하고 JSON으로 저장/불러오기할 수 있는 Python 패키지입니다.

---

## (1) 프로젝트 개요

`todo_manager`는 Python 기말 프로젝트로 제작된 할 일 관리 패키지입니다.  
일반 할 일(`Task`)과 반복 할 일(`RecurringTask`)을 분리하여 관리하며,  
우선순위·태그·완료 여부로 필터링하고 JSON 파일로 영구 저장할 수 있습니다.

---

## (2) 설치 방법

```bash
# 1. 가상환경 생성 및 활성화
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. 패키지 설치
pip install .

# 3. 의존성 설치 (테스트·스타일 검사용)
pip install -r requirements.txt
```

---

## (3) 빠른 시작 (Quick Start)

```python
from todo_manager import Task, RecurringTask, print_task_list, save_tasks_to_json

# 일반 할 일 생성
t1 = Task("과제 제출", "2025-12-31", "high", ["학교"])
t2 = Task("책 읽기", "2025-12-20", "low", ["취미"])

# 반복 할 일 생성
t3 = RecurringTask("매일 운동", "2025-12-31", "medium", ["건강"], "daily")

# 완료 처리
t2.complete()

# 목록 출력
print_task_list([t1, t2, t3])

# JSON으로 저장
save_tasks_to_json([t1, t2, t3], "my_tasks.json")
```

**출력 예시:**
```
1. ⬜ [HIGH] 과제 제출 (마감: 2025-12-31, 태그: 학교)
2. ✅ [LOW] 책 읽기 (마감: 2025-12-20, 태그: 취미)
3. ⬜ [MEDIUM] 매일 운동 (마감: 2025-12-31, 태그: 건강) [반복: 매일]
```

---

## (4) 주요 기능

| 기능 | 설명 |
|------|------|
| `Task` | 제목·마감일·우선순위·태그를 가진 기본 할 일 클래스 |
| `RecurringTask` | Task를 상속한 반복 할 일 클래스 (daily/weekly/monthly) |
| `complete()` | 할 일을 완료 상태로 변경 |
| `save_tasks_to_json()` | 할 일 목록을 JSON 파일로 저장 |
| `load_tasks_from_json()` | JSON 파일에서 할 일 목록 불러오기 |
| `filter_by_priority()` | 우선순위로 필터링 |
| `filter_by_tag()` | 태그로 필터링 |
| `get_incomplete_tasks()` | 미완료 할 일만 필터링 |

---

## (5) 테스트 실행 방법

```bash
# 프로젝트 루트에서 실행
pytest

# 상세 출력
pytest -v
```

**테스트 결과 예시:**
```
collected 16 items

tests/test_core.py ........   [ 50%]
tests/test_utils.py ........  [100%]

16 passed in 0.12s
```

---

## (6) 작성자 정보

- **이름**: 홍길동  
- **학번**: 20241234  
- **이메일**: honggildong@example.com  
- **GitHub**: https://github.com/honggildong/todo_manager

- **GitHub**: https://github.com/Leesj0201/todo_manager