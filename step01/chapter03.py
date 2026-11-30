# 1. 변수 - 값에 붙이는 이름표

role = "user"
content = "연차는 며칠이야?"

print(role)
print(content)
print(id(role))
print(id(content))


# 2. 기본 자료형

model = "gpt-6-luna"       # str   문자열
max_tokens = 500           # int   정수
temperature = 0.7          # float 실수
stream = False             # bool  참/거짓
reply = None               # None  값 없음

print(type(model))
print(type(max_tokens))
print(type(temperature))
print(type(stream))
print(type(reply))


# 3. 형(타입) 변환

user_input = "15"

print(user_input + "1")       # 문자열 + 문자열 = 이어 붙이기
print(int(user_input) + 1)    # 정수 + 정수 = 덧셈
print(str(15) + "일")         # 정수를 문자열로
print(float("0.7"))           # 문자열을 실수로


# 4. 산술 연산자

total_days = 38
print(total_days // 7, total_days % 7)   # 38일은 몇 주 며칠?
print(10 / 4, 10 // 4, 2 ** 10)



# 예제 - LLM 사용 비용 계산

input_tokens = 1200     # 보낸 토큰
output_tokens = 350     # 받은 토큰
price_per_1k = 0.6      # 1,000 토큰당 가격 (가상)

cost = (input_tokens + output_tokens) / 1000 * price_per_1k
print(cost)
print(round(cost, 4))


# 5. 비교 논리 연산자

role = "user"
years = 2
is_admin = False

print(years >= 1)
print(years == 1)
print(role == "user")
print(years >= 1 and not is_admin)
print(role == "user" or role == "assistant")


# 6. 대입(할당) 연산자

count = 0
count += 1      # count = count + 1 과 같다
count += 1
print(count)


# 7. 실습

join_months = 8
leave_day_per_month = 1
leave_days = join_months * leave_day_per_month
print(leave_days)

business_drip_day = 3
meal_expenses = 30000
accommodation_expenses = 100000
total_expenses = meal_expenses * business_drip_day + accommodation_expenses * (business_drip_day - 1)
print(total_expenses)

conversation_count = 10
input_tokens = 800
output_tokens = 300
input_expenses = 0.15/1000
output_expenses = 0.6/1000
total_expenses = conversation_count * (input_tokens * input_expenses + output_tokens * output_expenses)
print(round(total_expenses, 2))