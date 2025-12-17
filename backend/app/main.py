from fastapi import FastAPI

from app.crud import create_note, delete_note, get_all_notes, get_note_by_id, update_note
from app.schemas import NoteCreate, NoteInDB

from fastapi.middleware.cors import CORSMiddleware
scS


#FastAPI 앱 인스턴스를 생성
app = FastAPI()
#기본 경로에서 서버작동 확인용 api 
@app.get("/", tags=["기본 확인"])
async def root():
    return{ "message": "회의록 API 작동 중!"}

app.add_middleware(
    CORSMiddleware,    # CORS  cross-origin(출처) sharing 
    allow_origins=["*"],  # 또는 ["http://localhost:3000"] 허용할 사이트 주소 출처 origin
    allow_credentials=True, # 쿠키나 로그인 정보도 함께 보낼 수 있게 허용 여부 ,True
    allow_methods=["*"],  # ["GET", "POSt"] 또는 ["*"]전체허용용
    allow_headers=["*"], # ["Content-Type", "Authorization"] 또는 ["*"]
)

# 운영 단계에서는 보안 강화 버전으로 고려해서 작업하세요!
#app.add_middleware(
#    CORSMiddleware,
#    allow_origins=["https://myfrontend.com"],  # 🔐 React 앱 도메인만 허용
#    allow_credentials=True,
#    allow_methods=["GET", "POST", "PUT", "DELETE"],  # 필요한 메서드만 허용
#    allow_headers=["Content-Type", "Authorization"],  # 인증 헤더 등 필요한 것만 허용
#)

#회의록 등록 (post)
@app.post("/notes", response_model=NoteInDB, tags=["회의록"] )
async def create_note_api(note:NoteCreate):
    return await create_note(note)

#회의록 전체 조회(get)
@app.get("/notes", response_model=list[NoteInDB], tags=["회의록"])
async def get_all_notes_api():
    return await get_all_notes()

#개별 회의록 조회 (/notes/{id})
@app.get("/notes/{note_id}", response_model=NoteInDB, tags=["회의록"])
async def get_note_by_id_api(note_id:str):
    return await get_note_by_id(note_id)

#개별 회의록 삭제( /notes/{id})
@app.delete("/notes/{note_id}", tags=["회의록"])
async def delete_note_api(note_id:str):
    return await delete_note(note_id)

#개별 회의록 수정
@app.put("/notes/{note_id}", response_model=NoteInDB, tags=["회의록"])
async def update_note_api(note_id:str , update_data:NoteCreate):
    return await update_note(note_id, update_data)
