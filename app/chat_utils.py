# 3. 내 모듈 만들기
# 3-1. 함수를 별도 파일로 옮기기
# step01/chat_utils.py
from datetime import datetime

ALLOWED_ROLES = {"system", "user", "assistant"}

# 8장 실습 확장 — 메시지에 현재 시각("%H:%M")을 함께 넣는다
def make_message(role, content):
    return {
        "role": role,
        "content": content,
        "time": datetime.now().strftime("%H:%M"),
    }

def add_message(conversation, role, content):
    conversation.append(make_message(role, content))

def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)

def is_valid_message(message):
    return ((message['role'] == 'system'
             or message['role'] == 'user'
             or message['role'] == 'assistant')
            and message['content'].strip() != '')

def trim_history(conversation, max_messages = 2):
    recent_messages = []
    added_messages_count = 0

    for m in conversation:
        if m['role'] == 'system':
            recent_messages.append(m)
        elif added_messages_count < max_messages:
            recent_messages.append(m)
            added_messages_count += 1
        else :
            recent_messages.append(m)
            for i, rm in enumerate(recent_messages):
                if rm['role'] != 'system':
                    recent_messages.pop(i)
                    break

    return recent_messages

if __name__ == "__main__":
    test = []
    add_message(test, "user", "테스트 메시지")
    print(format_history(test))