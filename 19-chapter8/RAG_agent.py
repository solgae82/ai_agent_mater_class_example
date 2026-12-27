from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.tools import tool
from langchain.agents import create_agent

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vectorstore = Chroma(
    persist_directory="chroma_data",
    embedding_function=embedding_model
)

retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k":3}
)

@tool
def search_docs(query: str) -> str: 
    """AI, 파이썬, 팻보험 관련 문서를 검색합니다."""
    docs = retriever.invoke(query)

    return "\n\n".join(doc.page_content for doc in docs)

result = search_docs.invoke({
    "query": "객체 지향 프로그래밍이란?"
})

print(type(result)) # <class 'str'>

print(result)
"""
정의: ORM은 객체 지향 프로그래밍에서 데이터베이스를 다루는 방법입니다.
설명: Django ORM은 Python 객체를 데이터베이스 테이블과 매핑해 SQL을 직접 작성하지 않고도 데이터베이스를 조작할 수 있습니다.
---
Pytest
정의: Pytest는 Python용 테스트 프레임워크로, 단위 테스트 및 기능 테스트를 작성하는 데 사용됩니다.

파이썬 기초 개념
---
OOP (Object-Oriented Programming)
정의: 객체 지향 프로그래밍(OOP)은 데이터와 그 데이터에 관련된 함수(메서드)를 하나의 "객체"로 묶어 표현하는 방식입니다.
설명: Python은 OOP를 지원하며, 클래스와 객체를 사용해 코드를 재사용성 높이고 유지보수를 용이하게 만듭니다.
---

예시: 예를 들어 파일 입출력에서 파일을 열고 닫는 작업을 자동으로 처리합니다.
---
Duck Typing (덕 타이핑)
정의: Python의 동적 타이핑 기법으로, 객체의 실제 유형이 아닌 동작을 기준으로 판단하는 것을 의미합니다.
예시: "오리가 울고 날면 오리다"라는 말에서 유래한 용어입니다.
---
Dynamic Typing (동적 타이핑)
"""

model = ChatOpenAI(model="gpt-6-luna")

agent = create_agent(
    model=model,
    tools=[search_docs],
    system_prompt="""
        당신은 도움이 되는 한국어 AI 어시스턴트입니다.
        질문에 답변하기 전에 search_docs 도구로 관련 문서를 검색하세요.
        검색된 문서의 내용을 근거로 답변하세요.
        근거가 부족하면 모른다고 답변하세요.
    """
)