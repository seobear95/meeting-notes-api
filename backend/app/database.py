from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

#.env 파일 불러오기 
load_dotenv()

#환경 변수
MONGO_URI  =  os.getenv("MONGO_URI")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME")
# print("**********************************////////////////////////////////\n")
# print(MONGO_URI)
# print(MONGO_DB_NAME)

#mongodb 클라이언트 생성
client = AsyncIOMotorClient(MONGO_URI)

#db 사용할 데이터베이스 지정해서 
db = client[MONGO_DB_NAME]

print(client.HOST)
print(db.name)
