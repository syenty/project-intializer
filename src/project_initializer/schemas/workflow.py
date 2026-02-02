"""워크플로우 DAG 스키마 정의."""

from enum import Enum
from typing import Any
from pydantic import BaseModel, Field


class ActionType(str, Enum):
    """실행 가능한 액션 타입."""

    CREATE_DIR = "create_dir"
    CREATE_FILE = "create_file"
    RENDER_TEMPLATE = "render_template"
    INIT_PACKAGE = "init_package"
    RUN_COMMAND = "run_command"


class WorkflowNode(BaseModel):
    """워크플로우의 단일 노드 (실행 단위).

    각 노드는 하나의 액션을 나타내며, 의존성을 가질 수 있습니다.
    """

    id: str = Field(
        ...,
        description="노드 고유 ID",
    )

    action: ActionType = Field(
        ...,
        description="실행할 액션 타입",
    )

    params: dict[str, Any] = Field(
        default_factory=dict,
        description="액션 파라미터",
    )

    depends_on: list[str] = Field(
        default_factory=list,
        description="의존하는 노드 ID 목록 (이 노드들이 완료되어야 실행)",
    )

    reason: str = Field(
        default="",
        description="이 액션을 선택한 이유 (LLM이 생성)",
    )

    class Config:
        """Pydantic 설정."""
        json_schema_extra = {
            "example": {
                "id": "create_src_dir",
                "action": "create_dir",
                "params": {"path": "src"},
                "depends_on": [],
                "reason": "소스 코드를 담을 디렉토리 생성"
            }
        }


class Workflow(BaseModel):
    """전체 워크플로우 DAG.

    여러 노드들의 실행 순서와 의존성을 정의합니다.
    """

    nodes: list[WorkflowNode] = Field(
        ...,
        description="실행할 노드 목록",
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="워크플로우 메타데이터 (생성 시간, LLM 모델 등)",
    )

    summary: str = Field(
        default="",
        description="워크플로우 전체 요약 (LLM이 생성)",
    )

    def get_execution_order(self) -> list[list[str]]:
        """의존성을 고려한 실행 순서를 반환 (위상 정렬).

        Returns:
            레벨별로 묶인 노드 ID 리스트.
            같은 레벨의 노드들은 병렬 실행 가능.
        """
        # 노드 ID -> 노드 매핑
        node_map = {node.id: node for node in self.nodes}

        # 진입 차수 계산
        in_degree = {node.id: len(node.depends_on) for node in self.nodes}

        # 실행 순서 (레벨별)
        execution_order: list[list[str]] = []

        while in_degree:
            # 진입 차수가 0인 노드들 (현재 레벨)
            current_level = [node_id for node_id, degree in in_degree.items() if degree == 0]

            if not current_level:
                raise ValueError("순환 의존성이 존재합니다")

            execution_order.append(current_level)

            # 현재 레벨 노드들 제거하고 진입 차수 업데이트
            for node_id in current_level:
                del in_degree[node_id]

                # 이 노드에 의존하는 노드들의 진입 차수 감소
                for other_id in in_degree:
                    if node_id in node_map[other_id].depends_on:
                        in_degree[other_id] -= 1

        return execution_order

    class Config:
        """Pydantic 설정."""
        json_schema_extra = {
            "example": {
                "nodes": [
                    {
                        "id": "create_root",
                        "action": "create_dir",
                        "params": {"path": "."},
                        "depends_on": [],
                        "reason": "프로젝트 루트 디렉토리"
                    },
                    {
                        "id": "create_src",
                        "action": "create_dir",
                        "params": {"path": "src"},
                        "depends_on": ["create_root"],
                        "reason": "소스 코드 디렉토리"
                    }
                ],
                "metadata": {
                    "created_at": "2024-01-01T00:00:00",
                    "llm_model": "ollama:llama3"
                },
                "summary": "Python FastAPI 프로젝트 구조 생성"
            }
        }
