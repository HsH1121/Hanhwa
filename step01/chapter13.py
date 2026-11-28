# 2. 첫 모델 — BaseModel
from typing import Literal
from pydantic import BaseModel, ValidationError


class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


msg = Message(role="user", content="연차는 며칠이야?")
print(msg)
print(msg.role)
print(msg.model_dump())
print(msg.model_dump_json())


# 3. 검증 실패 — ValidationError
try:
    Message(role="admin", content=123)
except ValidationError as e:
    print(e)


# 4. 자동 형 변환
class Settings(BaseModel):
    model: str = "gpt-6-luna"
    max_tokens: int = 500
    temperature: float = 0.7
    stream: bool = False

    def __str__(self):
        return (f'type(max_tokens): {type(self.max_tokens)}'
                f', type(temperature): {type(self.temperature)}'
                f', type(stream): {type(self.stream)}')


s = Settings(max_tokens="1000", temperature="0.2", stream="true")
print(s)

try:
    Settings(max_tokens="많이")
except ValidationError as e:
    print(e)


# 5. 세부 조건 — Field와 field_validator
# 5-1. Field로 길이 제한
from pydantic import Field

class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1, max_length=2000)


# 5-2. field_validator로 직접 규칙 추가
from pydantic import field_validator

class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1, max_length=2000)

    @field_validator("content")
    @classmethod
    def strip_content(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("내용이 비어 있다")
        return value


# 6. 챗봇의 모델 만들기 — app/models.py
# app/models.py
from typing import Literal

from pydantic import BaseModel, Field, field_validator

Role = Literal["system", "user", "assistant"]


class Message(BaseModel):
    role: Role
    content: str = Field(min_length=1, max_length=2000)

    @field_validator("content")
    @classmethod
    def strip_content(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("내용이 비어 있다")
        return value


SESSION_ID_PATTERN = r"^[A-Za-z0-9_-]{1,64}$"  # 영문·숫자·_·-만, 64자까지 (파일 이름으로 쓰기 때문)


class ChatRequest(BaseModel):
    session_id: str = Field(pattern=SESSION_ID_PATTERN, examples=["user01"])
    message: str = Field(min_length=1, max_length=2000, examples=["연차는 며칠이야?"])


class ChatResponse(BaseModel):
    session_id: str
    reply: str
    turns: int


class ConversationData(BaseModel):
    session_id: str
    messages: list[Message] = []