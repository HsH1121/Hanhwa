# 1. 문자열 만들기
a = "큰따옴표"
b = '작은따옴표'
c = """여러 줄을
그대로 담는다"""
d = "저는 '홍길동'입니다."
e = '저는 \'홍길동\'입니다.'

print(a)
print(b)
print(c)
print(d)
print(e)


# 2. 인덱싱과 슬라이싱
title = "제2조 (연차 휴가)"

print(len(title))     # 글자 수
print(title[0])       # 첫 글자
print(title[-1])      # 마지막 글자
print(title[0:3])     # 0번부터 3번 앞까지
print(title[4:])      # 4번부터 끝까지


'''3. 자주 쓰는 문자열 메서드'''
# 3-1. 공백 제거 — strip()
user_input = "   연차는 며칠이야?   "

print("[" + user_input + "]")
print("[" + user_input.strip() + "]")

# 3-2. 대소문자 — lower() upper()
role = "User"
print(role.lower(), role.upper())

# 3-3. 검색 — in startswith() find() replace()
line = "입사 1년 이상 직원은 연 15일의 연차가 부여된다."

print("연차" in line)
print("출장" in line)
print(line.startswith("입사"))
print(line.find("15일"))
print(line.replace("15일", "20일"))

# 3-4. 나누기와 합치기 — split() join()
keywords = "연차, 출장, 보안, 교육"
words = keywords.split(", ")
print(words)
print(" / ".join(words))


# 4. f-string — 값을 끼워 넣은 문장
name = "규정 도우미"
company = "에이랩"
days = 15

print(f"안녕하세요. {company}의 {name}입니다.")
print(f"연차는 {days}일, 반차로 쓰면 {days * 2}번이다.")


# 형식 지정
cost = 0.9299999999999999
price = 1000000

print(f"비용: {cost:.2f}달러")
print(f"교육비 한도: {price:,}원")
print(f"[{'user':>10}]")
print(f"[{'user':<10}]")


# f-string으로 시스템 프롬프트 만들기
company = "에이랩"
name = "규정 도우미"

system_prompt = f"""너는 {company}의 {name}다.
아래 규칙을 지켜라.
1. 사내 규정에 있는 내용만 답한다.
2. 모르면 모른다고 답한다."""

print(system_prompt)


# 5. 실습
# 기본
text = "제 비밀번호는 abc123입니다"
password_start = text.find('는 ') + 2
password_end = text.find('입니다')
password = text[password_start:password_end].strip()
print(text[:password_start] + '*' * len(password) + text[password_end:])

# 확장
header = "제3조 (출장)"
parts = header.split(" ", 1)
number = parts[0]
name = parts[1]
print(number, "/", name.strip("()"))

# 도전
role = "assistant"
content = "입사 1년 이상이면 연 15일이다."
print(f"[{role:>9}] {content}")
role = "user"
content = "연차는 며칠이야?"
print(f"[{role:>9}] {content}")