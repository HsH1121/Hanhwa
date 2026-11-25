conversation = [
    {"role": "system", "content": "너는 사내 규정 도우미다."},
    {"role": "user", "content": "연차는 며칠이야?"},
    {"role": "assistant", "content": "입사 1년 이상이면 연 15일이다."},
    {"role": "user", "content": "출장비 한도는?"},
    {"role": "assistant", "content": "식비 30,000원, 숙박비 100,000원이다."},
]


# 1. 조건문 — `if` `elif` `else`
# 1-1. 기본 형태
message = conversation[1]

if message["role"] == "user":
    print("사용자 질문이다")


# 1-2. 여러 갈래 — elif else
role = "assistant"

if role == "user":
    prefix = "👤"
elif role == "assistant":
    prefix = "🤖"
else:
    prefix = "⚙️"

print(prefix)


# 1-3. 빈 값 검사
user_input = "   "

if not user_input.strip():
    print("질문을 입력해 주세요.")


# 2. 반복문 — `for`
# 2-1. 대화 전체 훑기
for message in conversation:
    print(message["role"], ":", message["content"])


# 2-2. 번호와 함께 — enumerate()
for i, message in enumerate(conversation):
    print(i, message["role"])


# 2-3. 건너뛰기와 멈추기 — continue break
for message in conversation:
    if message["role"] == "system":
        continue                      # 이번 차례는 건너뛴다
    if message["role"] == "user":
        print(f"👤 {message['content']}")
    else:
        print(f"🤖 {message['content']}")

# 금칙어 검사처럼 하나만 찾으면 되는 경우에는 찾자마자 break로 반복을 끝낸다.
banned = ["비밀번호", "주민번호", "계좌"]
text = "내 비밀번호를 바꾸고 싶어"

found = False
for word in banned:
    if word in text:
        found = True
        break                         # 더 볼 필요 없으니 멈춘다
print(found)


# 2-4. 정해진 횟수만큼 — range()
for i in range(3):
    print(i)


# 3. 반복문 — while과 터미널 챗봇
print("앵무새 챗봇입니다. '종료'를 입력하면 끝납니다.")
conversation = []

while True:
    user_input = input("👤 ").strip()

    if user_input == '기록':
        for m in conversation:
            print('role: ', m['role'], ', content: ', m['content'])
        continue
    elif not user_input:
        continue
    elif user_input == "종료":
        print("대화를 종료합니다.")
        break


    conversation.append({"role": "user", "content": user_input})
    reply = f"'{user_input}'라고 하셨네요."
    conversation.append({"role": "assistant", "content": reply})
    print(f"🤖 {reply}")

print(f"총 메시지 수: {len(conversation)}")


# 4. 컴프리헨션 — 반복문 한 줄로 작성하기
questions = [
    m["content"]
    for m in conversation
    if m["role"] == "user"
]
print(questions)


# 4-2. 변환만 하기
lengths = [len(m["content"]) for m in conversation]
print(lengths)


# 4-3. 하나라도 만족하는가 — any()
print(any(word in text for word in banned))


# 4-4. 개수 세기 — 딕셔너리 + get()
counts = {}
for m in conversation:
    counts[m["role"]] = counts.get(m["role"], 0) + 1
print(counts)


# . 실습
assistant_reply = [
    '🤖 ' + m['content']
    for m in conversation
    if m['role'] == 'assistant'
]
print(assistant_reply)

content_longer_than_10 = [
    m['role']
    for m in conversation
    if len(m['content']) >= 10
]