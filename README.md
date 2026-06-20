# Python PC 게임 프로젝트

파이썬을 사용한 PC 게임 개발 프로젝트입니다.

## 설치 방법

### 1. Python 설치
Python 3.8 이상이 필요합니다.

### 2. 의존성 설치
```bash
pip install -r requirements.txt
```

## 게임 실행

```bash
python main.py
```

## 프로젝트 구조

```
├── main.py           # 메인 실행 파일
├── requirements.txt  # 패키지 의존성
├── game/
│   ├── __init__.py
│   ├── game.py      # 게임 클래스
│   ├── player.py    # 플레이어 클래스
│   └── enemy.py     # 적 클래스
└── assets/
    ├── images/      # 이미지 파일
    └── sounds/      # 사운드 파일
```

## 사용 기술

- **Pygame**: 게임 개발 라이브러리
- **Python 3.8+**: 프로그래밍 언어

## 조작법

- `화살표` 또는 `WASD`: 이동
- `Space`: 공격/점프
- `ESC`: 게임 종료

## 개발 진행 상황

- [ ] 기본 게임 루프 구현
- [ ] 플레이어 캐릭터 구현
- [ ] 적 AI 구현
- [ ] 충돌 감지 시스템
- [ ] 점수/UI 시스템
- [ ] 레벨 디자인
- [ ] 사운드 효과
- [ ] 게임 완성
