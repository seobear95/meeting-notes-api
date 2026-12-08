from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class NoteCreate(BaseModel):
    title:str = Field(..., example="10월회의")
    content:str = Field(..., example="회의 내용을 정리했습니다. 추가..")
    writer:str = Field(..., example="홍길동")


class NoteInDB(NoteCreate):
    # React가 수정·삭제할 수 있도록 API 응답에 일반적인 id 필드를 사용합니다.
    id:Optional[str] = None
    created_at:datetime = Field(default_factory=datetime.now)
