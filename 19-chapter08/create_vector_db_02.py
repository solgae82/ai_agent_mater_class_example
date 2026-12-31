from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from document_chunking_01 import ai_chunks, insurance_chunks

# 임베딩 모델을 설정합니다.
embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

# 1. 모든 청크를 하나의 리스트로 합친다.
all_chunks = ai_chunks + insurance_chunks

# 2. Chroma DB를 영구적으로 저장할 경로 설정
persist_directory = "chroma_data"

# 3. Chroma DB 생성 및 저장
# vectorstore = Chroma.from_documents(
#     documents=all_chunks,
#     embedding=embedding_model,
#     persist_directory=persist_directory
# )

# 생성 DB 확인
# print(type(vectorstore)) # <class 'langchain_chroma.vectorstores.Chroma'>

# print(len(vectorstore.get()["ids"])) # 212