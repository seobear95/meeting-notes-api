from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class NoteCreate(BaseModel):
    title:str = Field(..., example="10월회의")
    content:str = Field(..., example="회의 내용을 정리했습니다. 추가..")
    writer:str = Field(..., example="홍길동")


class NoteInDB(NoteCreate):
    id:Optional[str] = Field(None, alias="_id")
    created_at:datetime = Field(default_factory=datetime.now)
