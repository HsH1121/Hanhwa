# step01/parrot.py
# 6장 3절에서 만든 앵무새 챗봇. 9·10·12장에서 계속 고쳐 가며 키운다.
# 9장부터 app 패키지를 불러오므로 실행: uv run python -m step01.parrot

# 9장 도전 — app/storage.py 연결
from app.storage import load_conversation, save_conversation

SESSION_ID = "me"
banned = ["비밀번호", "주민번호", "계좌"]   # 6장 도전 ② 금칙어

print("앵무새 챗봇입니다. '종료'를 입력하면 끝납니다.")
conversation = load_conversation(SESSION_ID)   # 시작할 때 이전 대화를 불러온다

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

    if any(word in user_input for word in banned):   # 금칙어가 있으면 저장하지 않고 경고만
        print("🤖 민감한 정보는 입력하지 마세요.")
        continue

    conversation.append({"role": "user", "content": user_input})
    reply = f"'{user_input}'라고 하셨네요."
    conversation.append({"role": "assistant", "content": reply})
    save_conversation(SESSION_ID, conversation)   # 메시지가 추가될 때마다 저장한다
    print(f"🤖 {reply}")

print(f"총 메시지 수: {len(conversation)}")
