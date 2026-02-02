# Project Initializer

AI 기반 프로젝트 자동 초기화 도구

사용자의 자연어 요구사항을 받아 자동으로 프로젝트 구조를 생성하는 CLI 도구입니다.

## 워크플로우

1️⃣ **사용자의 자연어 요구사항** → **텍스트 입력**

2️⃣ **구조화된 JSON으로 파싱** → **LLM**
- 요구사항 해석
- JSON 스키마에 맞춰 변환
- 부족한 정보는 `null`

3️⃣ **해당 JSON 검증** → **Developer**
- 필수값 확인
- 최소 정보 없으면 사용자에게 재요청

4️⃣ **Workflow 생성** → **LLM**
- JSON 기반으로 DAG 설계
- 단계별 실행 순서 결정
- 선택 이유 기록

5️⃣ **Workflow 수행** → **Developer**
- 실제 디렉토리, 파일 생성
- 패키지/zip 생성
- 템플릿 렌더링

6️⃣ **Output 생성** → **Developer**
- 최종 zip 파일
- 선택 이유 + 워크플로우 요약

## 패키지 구조

```
project-initializer/
├── src/project_initializer/
│   ├── cli.py              # CLI 진입점
│   ├── schemas/            # Pydantic 스키마 정의
│   │   ├── requirement.py  # 요구사항 JSON 스키마
│   │   └── workflow.py     # 워크플로우 DAG 스키마
│   ├── llm/                # LLM 연동 (2, 4단계)
│   │   ├── client.py       # Ollama 클라이언트
│   │   ├── parser.py       # 자연어 → JSON 파싱
│   │   └── planner.py      # JSON → Workflow 생성
│   ├── validator/          # JSON 검증 (3단계)
│   │   └── validate.py     # Pydantic 기반 검증
│   ├── executor/           # Workflow 실행 (5단계)
│   │   ├── engine.py       # DAG 실행 엔진
│   │   ├── renderer.py     # Jinja2 템플릿 렌더링
│   │   └── actions/        # 실행 가능한 액션들
│   │       ├── filesystem.py
│   │       ├── template.py
│   │       └── package.py
│   ├── templates/          # 프로젝트 템플릿
│   │   ├── python/
│   │   ├── javascript/
│   │   ├── rust/
│   │   └── common/
│   └── packager/           # 출력 생성 (6단계)
│       └── output.py       # ZIP + 요약 생성
└── tests/
```

## 기술 스택

- **Python 3.10+**
- **LLM**: Local LLM (Ollama)
- **JSON 스키마**: Pydantic
- **템플릿 엔진**: Jinja2
- **CLI 프레임워크**: Click

## 설치

```bash
pip install -e .
```

## 사용법

```bash
# 대화형 모드
project-init -i

# 직접 입력
project-init "Create a FastAPI web application with PostgreSQL"

# 출력 디렉토리 지정
project-init "Rust CLI tool" -o ./my-project
```

## 개발 상태

🚧 **진행 중** - 기본 구조 완성, 각 모듈 구현 예정
