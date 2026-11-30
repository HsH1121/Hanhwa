# 1. 파일 읽기
# step01/prepare_data.py
from pathlib import Path

Path("data").mkdir(exist_ok=True)
print("datax 폴더 준비 완료")


# 1-1. 파일 열기의 기본 형태
with open("data/regulations.txt", "r", encoding="utf-8") as f:
    text = f.read()

print(type(text))
print(len(text))
print(text.splitlines()[0])


# 1-2. 줄 단위로 읽기
with open("data/regulations.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(len(lines))
print(repr(lines[2]))


# 1-3. 한 줄씩 돌면서 찾기
with open("data/regulations.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if "연차" in line:
            print(line)

# 컴프리헨션으로 조항 제목만 뽑을 수도 있다.
with open("data/regulations.txt", "r", encoding="utf-8") as f:
    titles = [line.strip() for line in f if line.startswith("제") and "조 (" in line]

print(titles)


# 2. 파일 쓰기
with open("data/chat.log", "w", encoding="utf-8") as f:
    f.write("[09:30] user: 연차는 며칠이야?\n")

with open("data/chat.log", "a", encoding="utf-8") as f:
    f.write("[09:30] assistant: 연 15일이다.\n")

with open("data/chat.log", "r", encoding="utf-8") as f:
    print(f.read())


# 3-2. 파이썬 ↔ JSON 문자열 — dumps loads
import json

conversation = [
    {"role": "user", "content": "연차는 며칠이야?"},
    {"role": "assistant", "content": "입사 1년 이상이면 연 15일이다."},
]

s = json.dumps(conversation)
print(type(s))
print(s)

# 한글이 \uc5f0 같은 코드로 바뀌었다. 한글을 그대로 두고 보기 좋게 줄을 나누려면 옵션을 준다.
print(json.dumps(conversation, ensure_ascii=False, indent=2))

# 반대로 JSON 문자열을 파이썬 값으로 바꿀 때는 loads를 쓴다.
data = json.loads('{"role": "user", "content": "출장비 한도는?", "count": 3, "ok": true, "memo": null}')
print(type(data))
print(data)


# 3-3. 파일로 저장하고 불러오기 — dump load
with open("data/conversation.json", "w", encoding="utf-8") as f:
    json.dump(conversation, f, ensure_ascii=False, indent=2)

with open("data/conversation.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(type(loaded), len(loaded))
print(loaded[-1]["content"])
print(loaded == conversation)


# 6. 실습
# 기본
def search_regulations(keyword, path="data/regulations.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if keyword in line]

for line in search_regulations("보안"):
    print(line)


# 확장
sections = {}
current = None
with open("data/regulations.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line.startswith("제") and "조 (" in line:
            current = line
            sections[current] = []
        elif line and current:
            sections[current].append(line)

for title, body in sections.items():
    print(title, len(body))