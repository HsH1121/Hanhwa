# 7. 코드를 재사용하는 단위 — 함수
# 함수 정의
def greet():
    print("안녕하세요. 사내 규정 도우미입니다.")

# 함수 호출(실행)
greet()
greet()


# 3. 매개변수와 반환값
# 3-1. 값을 받고 돌려주기
def make_message(role, content):
    return {"role": role, "content": content}

msg = make_message("user", "연차는 며칠이야?")
print(msg)


# 3-2. `print`와 `return`은 다르다
# - `print()`는 화면에 보여 줄 뿐 값을 돌려주지(return) 않는다.
result = print("hi")
print(result)


# 3-3. 함수 안에서 다른 함수 부르기
def add_message(conversation, role, content):
    conversation.append(make_message(role, content))

conversation = []
add_message(conversation, "system", "너는 사내 규정 도우미다.")
add_message(conversation, "user", "연차는 며칠이야?")
add_message(conversation, "assistant", "입사 1년 이상이면 연 15일이다.")
add_message(conversation, "user", "출장비 한도는?")

print(len(conversation))


# 4. 기본값과 키워드 인자
# 4-1. 기본값
def last_messages(conversation, n=2):
    return conversation[-n:]

print(len(last_messages(conversation)))       # n을 안 주면 2
print(len(last_messages(conversation, 3)))    # 위치로 전달
print(last_messages(conversation, n=1))       # 이름으로 전달


# 4-2. 옵션에 따라 다르게 동작하는 함수
def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)

print(format_history(conversation))
print("---")
print(format_history(conversation, show_system=True))


# 5. 여러 값 돌려주기
def count_by_role(conversation):
    user_count = 0
    assistant_count = 0
    for m in conversation:
        if m["role"] == "user":
            user_count += 1
        elif m["role"] == "assistant":
            assistant_count += 1
    return user_count, assistant_count

users, assistants = count_by_role(conversation)
print(users, assistants)


# 6. 독스트링 — 함수 설명서
def contains_banned(text, banned=("비밀번호", "주민번호", "계좌")):
    """금칙어가 하나라도 있으면 True를 돌려준다."""
    return any(word in text for word in banned)

print(contains_banned("비밀번호 바꾸는 법"))
print(contains_banned("연차 신청 방법"))
print(contains_banned("메신저 전송", banned=["메신저"]))


# 7. 변수의 범위 — 함수 안과 밖
total = 0

def add_cost(cost):
    total = cost        # 함수 안에서 새로 만든 변수
    return total

add_cost(5)
print(total)


# 전역 변수(global variable)
# - 함수 내에서 변수 앞에 `global` 키워드를 붙여 선언한다.
total = 0

def add_cost2(cost):
    global total
    total = cost

add_cost2(5)
print(total)


# 8. 기본값의 함정 — 리스트를 기본값으로 쓰지 않는다
def start_message(role, content, conversation=[]):
    conversation.append({"role": role, "content": content})
    return conversation

a = start_message("user", "첫 대화")
b = start_message("user", "새 대화")
print(b)


# 해결 방법은 기본값을 None으로 두고 함수 안에서 새 리스트를 만드는 것이다.
def start_message(role, content, conversation=None):
    if conversation is None:
        conversation = []
    conversation.append({"role": role, "content": content})
    return conversation

print(start_message("user", "첫 대화"))
print(start_message("user", "새 대화"))


# 9. 실습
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

# 도전
def estimate_tokens(text):
    return len(text) // 2 + 1

def total_tokens(conversation):
    return sum(estimate_tokens(m["content"]) for m in conversation)

print(total_tokens(conversation))