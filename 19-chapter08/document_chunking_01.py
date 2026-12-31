from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. AI 용어 로드 (텍스트 파일)
ai_loader = TextLoader("data/Python_AI_Glossary_Guide.txt", encoding="utf-8")
ai_docs = ai_loader.load()

# print(type(ai_docs)) # <class 'list'>
# print(len(ai_docs)) # 1
# print(type(ai_docs[0])) # <class 'langchain_core.documents.base.Document'>
# print(ai_docs[0].metadata) # {'source': 'data/Python_AI_Glossary_Guide.txt'}
# print(ai_docs[0].page_content) # 파이썬 기초 개념...
# print(ai_docs)
"""
[
    Document(
        metadata={'source': 'data/Python_AI_Glossary_Guide.txt'},
        page_content='파이썬 기초 개념...'
    )
]
"""

# 2. 팻보험 약관 로드 (PDF 파일)
insurance_loader = PyPDFLoader("data/meritz_pet_insurance.pdf")
insurance_docs = insurance_loader.load()

# print(len(insurance_docs)) # 28 

# print(insurance_docs[0].metadata)
"""
{'producer': 'iLovePDF', 'creator': 'PyPDF', 'creationdate': '', 
'moddate': '2024-10-11T00:26:06+00:00', 
'source': 'data/meritz_pet_insurance.pdf', 'total_pages': 28, 
'page': 0, 'page_label': '1'}
"""

# print(insurance_docs[0].page_content[:100])
"""
장기 약관_제2024-8호
반려동물 실손의료비보험
(무)펫퍼민트 Puppy&Family보험2404
보험약관
판매버전  1.0
판매개시  2024. 4. 1
※본 약관은 관계 법령 
"""


# 청킹 설정: 200자씩 자르고, 인접한 청크 사이 20자는 겹치게 (overlap) 설정
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=20
)

# AI 용어 청킹
ai_chunks = text_splitter.split_documents(ai_docs)

# 팻보험 청킹
insurance_chunks = text_splitter.split_documents(insurance_docs)    

# print("-----chunk 확인 ------")

# print(len(ai_chunks)) # 100
# print(len(insurance_chunks)) #112

# print(ai_chunks[0])
"""
page_content='파이썬 기초 개념
---
OOP (Object-Oriented Programming)
정의: 객체 지향 프로그래밍(OOP)은 데이터와 그 데이터에 관련된 함수(메서드)를 하나의 "객체"로 묶어 표현하는 방식입니다.
설명: Python은 OOP를 지원하며, 클래스와 객체를 사용해 코드를 재사용성 높이고 유지보수를 용이하게 만듭니다.
---' metadata={'source': 'data/Python_AI_Glossary_Guide.txt'}
"""

# print(" chunk 2 ")
# print(len(ai_chunks[0].page_content)) # 189
# print(max(len(doc.page_content) for doc in ai_chunks)) # 199

# 1. AI 용어 청크에 메타데이터 추가(구분용)
for chunk in ai_chunks: 
    chunk.metadata['source_type']="glossary"
    chunk.metadata['category']="AI & Python"

# 2. 팻보험 청크에 메타데이터 추가(구분용)
for chunk in insurance_chunks: 
    chunk.metadata['source_type']="insurance"
    chunk.metadata['category']="Pet Insurance"

# print(f"ai_chunk.metadata=>{ai_chunks[0].metadata}")
"""
ai_chunk.metadata=>{'source': 'data/Python_AI_Glossary_Guide.txt', 
'source_type': 'glossary', 'category': 'AI & Python'}
"""

# print(f"insurance_chunks.metadata=>{insurance_chunks[0].metadata}")
"""
insurance_chunks.metadata=>{'producer': 'iLovePDF', 
'creator': 'PyPDF', 'creationdate': '', 'moddate': '2024-10-11T00:26:06+00:00', 
'source': 'data/meritz_pet_insurance.pdf', 'total_pages': 28, 'page': 0, 'page_label': '1', 
'source_type': 'insurance', 'category': 'Pet Insurance'}
"""