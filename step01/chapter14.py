# 2. requests로 GET 요청 보내기
# step01/chapter14.py
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)

print(response.status_code)
print(response.headers["Content-Type"])

data = response.json()
print(type(data))
print(data["id"], data["userId"])
print(data["title"])


# 2-2. 쿼리 매개변수 — params
response = requests.get(
    "https://jsonplaceholder.typicode.com/comments",
    params={"postId": 1},
    timeout=10,
)
print(response.url)

comments = response.json()
print(type(comments), len(comments))
print(comments[0]["email"])


# 3. POST 요청 — 데이터 보내기
new_post = {
    "title": "연차 신청 질문",
    "body": "연차는 며칠 전까지 신청해야 하나요?",
    "userId": 1,
}
response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post,
    timeout=10,
)
print(response.status_code)
print(response.json())


# 4. LLM API 요청 미리 보기
# 예시
import os
import requests

response = requests.post(
    "https://api.openai.com/v1/chat/completions",
    headers={"Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}"},
    json={
        "model": "gpt-6-luna",
        "messages": [
            {"role": "system", "content": "너는 사내 규정 도우미다."},
            {"role": "user", "content": "연차는 며칠이야?"},
        ],
    },
    timeout=30,
)
reply = response.json()["choices"][0]["message"]["content"]


# 6. 실습
# 도전
import functools
import time

def retry(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for attempt in range(1, 4):
            try:
                return func(*args, **kwargs)
            except (requests.ConnectionError, requests.Timeout) as e:
                print(f"[retry] {attempt}번째 실패: {type(e).__name__}")
                if attempt == 3:
                    raise
                time.sleep(1)
    return wrapper


# 5. 에러 처리
import requests

@retry
def fetch_post(post_id: int) -> dict | None:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()             # 4xx, 5xx이면 실패하여 재시도를 한다
    return response.json()


def fetch_post_without_retry(post_id: int) -> dict | None:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()             # 4xx, 5xx이면 예외를 일으킨다
        return response.json()
    except requests.HTTPError as e:
        print(f"HTTP 에러: {e}")
    except requests.Timeout:
        print("응답 시간 초과")
    except requests.ConnectionError:
        print("서버에 연결할 수 없다")
    return None


print(fetch_post(1)["id"])
print(fetch_post(999))

# 주소가 아예 없는 경우도 확인해 본다. 내 컴퓨터의 아무도 쓰지 않는 포트로 요청한다.
try:
    requests.get("http://127.0.0.1:9999", timeout=3)
except requests.ConnectionError as e:
    print("연결 실패:", type(e).__name__)


# 6. 실습
# 기본
user = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10).json()
print(user["name"], "/", user["company"]["name"])

# 확장
todos = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    params={"userId": 1},
    timeout=10,
).json()
done = [t for t in todos if t["completed"]]
print(len(todos), len(done))