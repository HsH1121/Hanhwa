# app/rag/loader.py
from pathlib import Path

import docx   # python-docx (uv add python-docx). Document 이름이 겹치므로 모듈째로 가져온다.
from docx.table import Table
from langchain_core.documents import Document
from pypdf import PdfReader

from app.rag.hwp_loader import HWPLoader

def load_txt(path: Path) -> list[Document]:
    """텍스트 파일 → Document 1개"""
    text = path.read_text(encoding="utf-8")
    return [Document(page_content=text, metadata={"source": path.as_posix()})]

def load_pdf(path: Path) -> list[Document]:
    """PDF → 페이지마다 Document 1개 (page는 0부터 센다)"""
    reader = PdfReader(path)
    return [
        Document(page_content=page.extract_text(), metadata={"source": path.as_posix(), "page": i})
        for i, page in enumerate(reader.pages)
    ]

def load_docx(path: Path) -> list[Document]:
    """워드(.docx) → Document 1개 (문단과 표를 문서에 나온 순서대로 이어 붙인다)"""
    word = docx.Document(str(path))
    blocks = []
    for item in word.iter_inner_content():          # 문단(Paragraph)과 표(Table)를 순서대로 꺼낸다
        if isinstance(item, Table):
            for row in item.rows:                   # 표는 한 행을 "칸 | 칸 | 칸" 한 줄로 만든다
                cells = [cell.text.strip() for cell in row.cells]
                if any(cells):
                    blocks.append(" | ".join(cells))
        elif item.text.strip():
            blocks.append(item.text.strip())
    return [Document(page_content="\n".join(blocks), metadata={"source": path.as_posix()})]

def load_document(path: str | Path) -> list[Document]:
    """파일 확장자에 맞는 방법으로 문서를 읽는다. (txt·pdf·hwp·docx)"""
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".txt":
        return load_txt(path)
    if suffix == ".pdf":
        return load_pdf(path)
    if suffix == ".hwp":
        return HWPLoader(path).load()
    if suffix == ".docx":
        return load_docx(path)
    raise ValueError(f"읽을 수 없는 형식이다: {suffix}")