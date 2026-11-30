# 2. 표준 모듈 가져다 쓰기
# 2-1. `import 모듈명`
import datetime
import random
import math

now = datetime.datetime.now()
print(type(now))
print(now.strftime("%Y-%m-%d %H:%M"))

greetings = ["안녕하세요!", "반갑습니다!", "무엇을 도와드릴까요?"]
print(random.choice(greetings))

print(math.ceil(7 / 2))


# 2-2. from 모듈 import 기능
from datetime import datetime
from math import ceil as round_up

print(datetime.now().year)
print(round_up(3.2))


# step01/chapter08.py
# import chat_utils
#
# conversation = []
# chat_utils.add_message(conversation, "system", "너는 사내 규정 도우미다.")
# chat_utils.add_message(conversation, "user", "연차는 며칠이야?")
# print(chat_utils.format_history(conversation, show_system=True))
# print(chat_utils.ALLOWED_ROLES)


# step01/chapter08.py
from app.chat_utils import add_message, format_history

conversation = []
add_message(conversation, "user", "연차는 며칠이야?")
add_message(conversation, "assistant", "입사 1년 이상이면 연 15일이다.")
print(format_history(conversation))


# 5-4. 코드에서 읽기
import os
from dotenv import load_dotenv

load_dotenv()          # .env 파일을 읽어 환경 변수로 등록

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("MODEL_NAME", "gpt-6-luna")
timeout = os.getenv("TIMEOUT_SECONDS", "30")

print("API 키 설정 여부:", bool(api_key))
print(f"모델: {model}")
print(f"타임아웃: {timeout} ({type(timeout).__name__})")
print(os.getenv("NOT_EXIST"))


# 6. 실습
# 기본 — app/chat_utils.py에 추가한 7장 실습 함수를 가져다 쓴다
from app.chat_utils import is_valid_message, trim_history

print(is_valid_message({"role": "user", "content": "연차?"}))
print(is_valid_message({"role": "admin", "content": "연차?"}))
print(is_valid_message({"role": "user", "content": "   "}))

history = []
add_message(history, "system", "너는 사내 규정 도우미다.")
add_message(history, "user", "연차는 며칠이야?")
add_message(history, "assistant", "입사 1년 이상이면 연 15일이다.")
add_message(history, "user", "출장비 한도는?")
for m in trim_history(history):
    print(m["role"], m["content"])


# 확장 — make_message()가 time을 함께 넣는지 확인
from app.chat_utils import make_message

print(make_message("user", "연차는 며칠이야?"))


# 도전
from app.config import MODEL_NAME, MAX_TOKENS

print(MODEL_NAME)
print(MAX_TOKENS)