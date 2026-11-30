# 1. 기다림의 문제
# step01/chapter16.py
import time

def fake_llm(question):
    time.sleep(1)                     # 응답을 기다리는 1초
    return f"'{question}' 답변"

start = time.perf_counter()
for q in ["연차", "출장", "보안"]:
    print(fake_llm(q))
print(f"걸린 시간: {time.perf_counter() - start:.1f}초")


# 2. async / await / asyncio
import asyncio
import time

async def fake_llm(question):
    await asyncio.sleep(1)            # 기다리는 동안 다른 일을 하도록 양보한다
    return f"'{question}' 답변"

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        fake_llm("연차"),
        fake_llm("출장"),
        fake_llm("보안"),
    )
    print(results)
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())


# 2-2. await를 빠뜨리면
result = fake_llm("연차")
print(result)
print(type(result))


# 2-3. await를 연달아 쓰면 동시가 아니다
async def fake_llm(q):
    print(f"{q} 시작")
    await asyncio.sleep(1)
    print(f"{q} 끝")
    return q

async def main():
    start = time.perf_counter()
    a = await fake_llm("연차")
    b = await fake_llm("출장")
    print(f"await 연달아: {time.perf_counter() - start:.1f}초")

    start = time.perf_counter()
    await asyncio.gather(fake_llm("연차"), fake_llm("출장"))
    print(f"gather: {time.perf_counter() - start:.1f}초")

asyncio.run(main())


# 2-4. 시간 제한 — asyncio.wait_for
async def slow_llm(q):
    await asyncio.sleep(5)
    return q

async def main():
    try:
        r = await asyncio.wait_for(slow_llm("연차"), timeout=2)
    except TimeoutError:
        print("2초 안에 답이 없어 취소했다")

asyncio.run(main())