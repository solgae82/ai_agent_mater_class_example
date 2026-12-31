from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

# 임베딩 모델 설정
embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

# 1. 저장된 데이터베이스를 다시 불러오기 (생성 아님!)
retrieved_vectorstore = Chroma(
    persist_directory="chroma_data",
    embedding_function=embedding_model
)

# 2. 로드가 성공했는지 검증합니다.
collection = retrieved_vectorstore.get()
# print(f"총 {len(collection['ids'])}개 문서 확인") # 총 212개 문서 확인


# 시작 

query = "객체 지향 프로그래밍이란?"

# 직접 호출방식
# results = retrieved_vectorstore.similarity_search(
#     query, # 검색 문장
#     k=3 # 유사도 높은 문서 3개 반환
# )

# for doc in results: 
#     print("-------------")
#     print("page_content=>",doc.page_content)
#     print("metadata=>",doc.metadata)
"""
-------------
page_content=> 정의: ORM은 객체 지향 프로그래밍에서 데이터베이스를 다루는 방법입니다.
설명: Django ORM은 Python 객체를 데이터베이스 테이블과 매핑해 SQL을 직접 작성하지 않고도 데이터베이스를 조작할 수 있습니다.
---
Pytest
정의: Pytest는 Python용 테스트 프레임워크로, 단위 테스트 및 기능 테스트를 작성하는 데 사용됩니다.
metadata=> {'source_type': 'glossary', 'category': 'AI & Python', 'source': 'data/Python_AI_Glossary_Guide.txt'}
-------------
page_content=> 파이썬 기초 개념
---
OOP (Object-Oriented Programming)
정의: 객체 지향 프로그래밍(OOP)은 데이터와 그 데이터에 관련된 함수(메서드)를 하나의 "객체"로 묶어 표현하는 방식입니다.
설명: Python은 OOP를 지원하며, 클래스와 객체를 사용해 코드를 재사용성 높이고 유지보수를 용이하게 만듭니다.
---
metadata=> {'source': 'data/Python_AI_Glossary_Guide.txt', 'source_type': 'glossary', 'category': 'AI & Python'}
-------------
page_content=> 예시: 예를 들어 파일 입출력에서 파일을 열고 닫는 작업을 자동으로 처리합니다.
---
Duck Typing (덕 타이핑)
정의: Python의 동적 타이핑 기법으로, 객체의 실제 유형이 아닌 동작을 기준으로 판단하는 것을 의미합니다.
예시: "오리가 울고 날면 오리다"라는 말에서 유래한 용어입니다.
---
Dynamic Typing (동적 타이핑)
metadata=> {'source_type': 'glossary', 'category': 'AI & Python', 'source': 'data/Python_AI_Glossary_Guide.txt'}
"""

# Retriever 생성 (다른 방식 호출)
retriever = retrieved_vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k":3}
)

# Retriever 실행
results = retriever.invoke(query)

print(type(retriever)) # <class 'langchain_core.vectorstores.base.VectorStoreRetriever'>
print(type(results)) # <class 'list'>

for doc in results: 
    print("-------invoke")
    print(doc.page_content)

"""
-------invoke
정의: ORM은 객체 지향 프로그래밍에서 데이터베이스를 다루는 방법입니다.
설명: Django ORM은 Python 객체를 데이터베이스 테이블과 매핑해 SQL을 직접 작성하지 않고도 데이터베이스를 조작할 수 있습니다.
---
Pytest
정의: Pytest는 Python용 테스트 프레임워크로, 단위 테스트 및 기능 테스트를 작성하는 데 사용됩니다.
-------invoke
파이썬 기초 개념
---
OOP (Object-Oriented Programming)
정의: 객체 지향 프로그래밍(OOP)은 데이터와 그 데이터에 관련된 함수(메서드)를 하나의 "객체"로 묶어 표현하는 방식입니다.
설명: Python은 OOP를 지원하며, 클래스와 객체를 사용해 코드를 재사용성 높이고 유지보수를 용이하게 만듭니다.
---
-------invoke
예시: 예를 들어 파일 입출력에서 파일을 열고 닫는 작업을 자동으로 처리합니다.
---
Duck Typing (덕 타이핑)
정의: Python의 동적 타이핑 기법으로, 객체의 실제 유형이 아닌 동작을 기준으로 판단하는 것을 의미합니다.
예시: "오리가 울고 날면 오리다"라는 말에서 유래한 용어입니다.
---
Dynamic Typing (동적 타이핑)
"""