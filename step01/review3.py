# ===== 3-1 서버 뼈대 =====
from fastapi import Depends, FastAPI, HTTPException

from step01._____ import Expense, ExpenseReport                 # ① 8장: 복습 2 파일을 모듈로 불러오기

app = _____(title="출장비 정산 API")                              # ② 15장: 앱 만들기

report = ExpenseReport.load("kim")


def get_report() -> ExpenseReport:
    return report


@app._____("/health")                                            # ③ 조회는 어떤 메서드?
def health():
    return {"status": "ok", "count": len(report)}