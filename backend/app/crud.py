from bson import ObjectId
from fastapi import HTTPException
from pymongo import ReturnDocument

from app.schemas import NoteCreate, NoteInDB
from app.database import db

#
# {
#  "title": "10월 회의",
#  "content": "내용 정리",
#  "writer": "홍길동"
# }
#


#회의록 생성  - create
async def create_note(note:NoteCreate)->NoteInDB:
    note_dict = note.model_dump()   #note.dict() 
    result =await db.notes.insert_one(note_dict)
    note_dict.pop("_id", None)
    note_dict["id"] = str(result.inserted_id)
    return NoteInDB(**note_dict) 


#전체 회의록 조회 - read
async def get_all_notes()->list[NoteInDB] :
    notes_cursor =  db.notes.find()  # await 절대 사용하지마라. 목록 == 책목록==노트목록 ==커서서
    notes = []
    async for note in notes_cursor:
        note["id"] = str(note["_id"])   # ✅ ObjectId → str 변환
        note.pop("_id", None)   # ✅ _id 제거
        notes.append(NoteInDB(**note))
    return notes

#개별 회의록 조회
async def get_note_by_id(note_id : str) -> NoteInDB:
    note  = await db.notes.find_one({"_id": ObjectId(note_id)})  #await 반드시 필요
    if not note : 
        raise HTTPException(status_code = 404, detail ="회의록을 찾을 수 없습니다.")
    note["id"] = str(note["_id"])
    note.pop("_id", None)
    return NoteInDB(**note)

#개별 회의록 삭제
async def delete_note(note_id:str) -> dict :
    result = await db.notes.delete_one({"_id": ObjectId(note_id)}) #await 반드시 필요.
    if result.deleted_count == 0 :
        raise HTTPException(status_code = 404, detail ="삭제할 회의록이 없습니다.")
    return {"message": "회의록 삭제 완료"}

# 개별 회의록 수정
async def update_note(note_id:str, updated_data:NoteCreate) -> NoteInDB:
    result = await db.notes.find_one_and_update( { "_id":ObjectId(note_id) },  #await 
                                           {"$set": updated_data.model_dump()} , 
                                           return_document=ReturnDocument.AFTER)
    if not result:
        raise HTTPException(status_code = 404, detail ="수정할 회의록을 찾을 수 없습니다.")
    
    result["id"] = str(result["_id"])
    result.pop("_id", None)
    return NoteInDB(**result)

