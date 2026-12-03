# 11. 의도를 드러내기 — 타입 힌트
# 1. 타입 힌트가 필요한 이유
# 예시
def last_messages(conversation, n=2):
    return conversation[-n:]

def last_messages(conversation: list[dict[str, str]], n: int = 2) -> list[dict[str, str]]:
    return conversation[-n:]


def add(x: int, y: int) -> int:
    return x + y

print(add(1, 2))


# 4. 챗봇 함수에 힌트 붙이기
# step01/chapter11.py
from typing import Literal

Role = Literal["system", "user", "assistant"]
Message = dict[str, str]
Conversation = list[Message]


def make_message(role: Role, content: str) -> Message:
    return {"role": role, "content": content}

def last_messages_with_type_hint(conversation: Conversation, n: int = 2) -> Conversation:
    return conversation[-n:]

def count_by_role(conversation: Conversation) -> dict[str, int]:
    counts: dict[str, int] = {}
    for m in conversation:
        counts[m["role"]] = counts.get(m["role"], 0) + 1
    return counts

def find_message(conversation: Conversation, keyword: str) -> Message | None:
    for m in conversation:
        if keyword in m["content"]:
            return m
    return None

def find_all_messages(conversation: Conversation, keyword: str) -> list[Message] | None:
    found_messages: list[Message] = []
    for m in conversation:
        if keyword in m["content"]:
            found_messages.append(m)
    if len(found_messages) > 0:
        return found_messages
    return None


conversation: Conversation = [
    make_message("user", "연차는 며칠이야?"),
    make_message("assistant", "입사 1년 이상이면 연 15일이다."),
]
print(last_messages_with_type_hint(conversation, 1))
print(count_by_role(conversation))
print(find_message(conversation, "연차"))
print(find_all_messages(conversation, "연차"))
print(find_message(conversation, "출장"))
print(find_all_messages(conversation, "출장"))


# 5. 힌트는 강제하지 않는다
print(make_message("admin", 123))


# 7. 힌트를 읽는 라이브러리 미리 보기
print(make_message.__annotations__)