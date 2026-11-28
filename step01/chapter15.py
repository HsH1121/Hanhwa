# 2. 첫 서버 띄우기
# step01/chapter15.py

from dotenv.variables import Literal
from fastapi import FastAPI, Query

app = FastAPI(title="메모 API")

@app.get("/")
def home():
    return {"message": "메모 API가 실행 중이다"}

@app.get("/hello/{name}")
def hello(name: str, times: int = 1, punctuation_mark: str = Query(pattern=r"^[?!]+$")):
    return {"greeting": f"안녕, {name}{punctuation_mark} " * times}