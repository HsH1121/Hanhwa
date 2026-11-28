# 4. 챗봇의 Conversation 클래스 완성하기
# app/conversation.py
from app.storage import load_conversation, save_conversation

Message = dict[str, str]

class ConversationError(Exception):
    """대화 처리 중 발생하는 에러"""


class Conversation:
    ALLOWED_ROLES = {"system", "user", "assistant"}           # 클래스 변수

    def __init__(self, session_id: str, system_prompt: str | None = None):
        self.session_id = session_id                         # 인스턴스 변수
        self.messages: list[Message] = []
        if system_prompt:
            self.add("system", system_prompt)

    def add(self, role: str, content: str) -> None:
        if role not in self.ALLOWED_ROLES:
            raise ConversationError(f"허용되지 않은 role: {role}")
        if not content.strip():
            raise ConversationError("content가 비어 있다")
        self.messages.append({"role": role, "content": content.strip()})

    def last(self, n: int = 2) -> list[Message]:
        return self.messages[-n:]

    @property
    def user_turns(self) -> int:
        return sum(1 for m in self.messages if m["role"] == "user")

    def to_text(self, show_system: bool = False) -> str:
        lines = []
        for m in self.messages:
            if m["role"] == "system" and not show_system:
                continue
            lines.append(f"[{m['role']}] {m['content']}")
        return "\n".join(lines)

    def save(self) -> None:
        save_conversation(self.session_id, self.messages)


    # 6. 실습
    def clear(self):
        cleared_messages = []
        for m in self.messages:
            if m["role"] == "system":
                cleared_messages.append(m)
        self.messages = cleared_messages

    @property
    def last_question(self):
        return self.messages[-1]["content"]

    @classmethod
    def load(cls, session_id: str) -> "Conversation":
        conv = cls(session_id)
        conv.messages = load_conversation(session_id)
        return conv

    def __len__(self) -> int:
        return len(self.messages)

    def __str__(self) -> str:
        return f"Conversation({self.session_id}, 메시지 {len(self)}개)"


# 4-6. 상속 — 사용자 정의 예외
class ConversationError(Exception):
    """대화 처리 중 발생하는 에러"""


