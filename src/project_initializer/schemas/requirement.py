"""요구사항 JSON 스키마 정의."""

from typing import Optional
from pydantic import BaseModel, Field


class DatabaseConfig(BaseModel):
    """데이터베이스 설정."""

    type: Optional[str] = Field(None, description="데이터베이스 종류 (postgresql, mysql, mongodb 등)")
    orm: Optional[str] = Field(None, description="ORM/ODM (sqlalchemy, prisma, mongoose 등)")


class AuthConfig(BaseModel):
    """인증/권한 설정."""

    method: Optional[str] = Field(None, description="인증 방식 (jwt, session, oauth 등)")
    providers: list[str] = Field(default_factory=list, description="OAuth 프로바이더")


class AuthorConfig(BaseModel):
    """저자 정보."""

    name: Optional[str] = Field(None, description="저자 이름")
    email: Optional[str] = Field(None, description="저자 이메일")


class ProjectRequirement(BaseModel):
    """사용자 요구사항을 구조화한 스키마.

    LLM이 자연어를 파싱해서 이 스키마에 맞춰 변환합니다.
    """

    # 필수 필드
    language: str = Field(
        ...,
        description="프로그래밍 언어 (python, javascript, typescript, java, rust, go 등)",
    )

    # 선택 필드
    language_version: Optional[str] = Field(
        None,
        description="언어 버전 (python: 3.11, java: 21, node: 20, rust: 1.75 등)",
    )

    project_name: Optional[str] = Field(
        None,
        description="프로젝트 이름 (사용자 지정 또는 LLM이 자동 생성)",
    )

    project_type: Optional[str] = Field(
        None,
        description="프로젝트 유형 (web, api, cli, library, desktop 등)",
    )

    framework: Optional[str] = Field(
        None,
        description="프레임워크 (fastapi, spring, springboot, express, react, nextjs, tauri 등)",
    )

    package_manager: Optional[str] = Field(
        None,
        description="패키지 매니저 (pip, npm, yarn, pnpm, cargo, maven 등)",
    )

    build_tool: Optional[str] = Field(
        None,
        description="빌드 도구 (gradle, maven, webpack, vite, rollup, esbuild 등)",
    )

    database: Optional[DatabaseConfig] = Field(
        None,
        description="데이터베이스 설정",
    )

    authentication: Optional[AuthConfig] = Field(
        None,
        description="인증/권한 설정",
    )

    features: list[str] = Field(
        default_factory=list,
        description="요구 기능 목록 (logging, testing, docker, ci/cd 등)",
    )

    dependencies: list[str] = Field(
        default_factory=list,
        description="추가 라이브러리/패키지",
    )

    license: Optional[str] = Field(
        None,
        description="라이센스 (MIT, Apache-2.0, GPL-3.0, BSD-3-Clause 등)",
    )

    author: Optional[AuthorConfig] = Field(
        None,
        description="저자 정보",
    )

    description: Optional[str] = Field(
        None,
        description="프로젝트 설명 (원본 자연어)",
    )

    class Config:
        """Pydantic 설정."""
        json_schema_extra = {
            "examples": [
                {
                    "language": "python",
                    "language_version": "3.11",
                    "project_name": "fastapi-rest-api",
                    "project_type": "api",
                    "framework": "fastapi",
                    "package_manager": "pip",
                    "database": {
                        "type": "postgresql",
                        "orm": "sqlalchemy"
                    },
                    "authentication": {
                        "method": "jwt",
                        "providers": []
                    },
                    "features": ["logging", "testing", "docker"],
                    "dependencies": ["pydantic", "uvicorn"],
                    "license": "MIT",
                    "author": {
                        "name": "John Doe",
                        "email": "john@example.com"
                    },
                    "description": "Create a FastAPI REST API with PostgreSQL"
                },
                {
                    "language": "java",
                    "language_version": "21",
                    "project_name": "springboot-rest-api",
                    "project_type": "api",
                    "framework": "springboot",
                    "package_manager": "maven",
                    "build_tool": "gradle",
                    "database": {
                        "type": "postgresql",
                        "orm": "jpa"
                    },
                    "features": ["logging", "testing", "docker"],
                    "dependencies": ["lombok", "springdoc-openapi"],
                    "license": "Apache-2.0",
                    "author": {
                        "name": "Jane Smith",
                        "email": "jane@example.com"
                    },
                    "description": "Create a Spring Boot REST API with PostgreSQL"
                }
            ]
        }
