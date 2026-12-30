from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.tools import tool
from langchain.agents import create_agent
from pydantic import BaseModel, Field


embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vectorstore = Chroma(
    persist_directory="chroma_data",
    embedding_function=embedding_model
)

class SearchInput(BaseModel): 
    query: str = Field(description="검색할 질문이나 키워드")
    source_type: str = Field(
        default="all",
        description="검색 대상: 'glossary' (AI/파이썬), 'insurance' (펫보험), 'all' (전체)"
    )
    k: int = Field(default=3, description="반환할 결과 개수")


@tool(args_schema=SearchInput)
def search_docs(query: str, source_type: str ="all", k: int=3) -> str: 
    """AI, 파이썬, 펫보험 관력 문서를 검색합니다."""

    search_kwargs = {"k":k}

    if source_type != "all": 
        search_kwargs["filter"] = {"source_type": source_type}

    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs=search_kwargs
    )
    
    docs = retriever.invoke(query)
    return "\n\n".join(doc.page_content for doc in docs)


# 테스트
# result = search_docs.invoke({
#     "query": "객체 지향 프로그래밍이란?",
#     "source_type": "insurance",
#     "k":2
# })

# print(result)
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
"""

# 에이전트 설정
model = ChatOpenAI(model="gpt-6-luna")

agent = create_agent(
    model=model,
    tools=[search_docs],
    system_prompt="""
        당신은 도움이 되는 한국어 AI 어시스턴트입니다.
        질문에 답변하기 전에 search_docs 도구로 관련 문서를 검색하세요.
        질문에 적합한 검색 대상과 검색 결과 개수를 결정하세요.
        검색된 문서의 내용을 근거로 답변하세요.
        근거가 부족하면 모른다고 답변하세요.
    """
)

query = "펫보험의 보장 내용 3가지를 알려줘."

messages = [{"role": "user", "content": query}]

result = agent.invoke({"messages": messages})

for msg in result["messages"]: 
    print(type(msg).__name__)
    print(msg.content)
    print("------------------")

""""
HumanMessage
펫보험의 보장 내용 3가지를 알려줘.
------------------
AIMessage
[{'arguments': '{"query":"펫보험 보장 내용 주요 보장 항목","source_type":"insurance","k":3}', 
'call_id': 'call_7fc924e89c2b45549f71e411863bc9c9', 'name': 'search_docs', 
'type': 'function_call', 'id': 'fc_0f662df87373d7bf006b352b1eebf487d08760f0353c6e5fd2', 
'status': 'completed'}]
------------------
ToolMessage
5.소비자가반드시알아두어야할상품의주요특성
...블라블라
------------------
AIMessage
[{'id': 'rs_0f662df87373d7bf006b352b22d8e887d083e5458bc98ebaa3', 'summary': [], 
'type': 'reasoning', 'content': [], 'encrypted_content': '암호화문자열'}, 
{'arguments': '{"query":"펫보험 통원 입원 수술 치료비 보장 보장 내용","source_type":"insurance","k":5}', 
'call_id': 'call_gsKvAnILmciRjwr9MeCoZUHU', 'name': 'search_docs', 'type': 'function_call', 
'id': 'fc_0f662df87373d7bf006b352b23259c87d0acd3b0f138872ff9', 'status': 'completed'}]
------------------
ToolMessage
치아 치과치료 확인서 진료차트 X-ray영상 진료비 세부내역서 기타
...블라블라
------------------
AIMessage
[{'id': 'rs_0f662df87373d7bf006b352b25283487d0bd305462613a179b', 
'summary': [], 'type': 'reasoning', 'content': [], 'encrypted_content': '암호화문자열'}, 
{'arguments': '{"query":"펫보험 배상책임 반려견 타인 신체 재물 손해 보장 담보",
"source_type":"insurance","k":3}', 'call_id': 'call_3j2tEJTKdKaw6fAK7O2vYKqE', 
'name': 'search_docs', 'type': 'function_call', 
'id': 'fc_0f662df87373d7bf006b352b25717c87d098514af6f2641010', 'status': 'completed'}]
------------------
ToolMessage
비례보상)
...블라블라
------------------
AIMessage
[{'id': 'rs_0f662df87373d7bf006b352b28677487d0aec3be47c9b4e3b1', 
'summary': [], 'type': 'reasoning', 'content': [], 'encrypted_content': '암호화문자열'}, 
{'type': 'text', 'text': '펫보험의 대표적인 보장 내용은 다음 3가지입니다.\n\n1. ..블라블라', 
'annotations': [], 'id': 'msg_0f662df87373d7bf006b352b28de2c87d08b6d885f045158d4',
'phase': 'final_answer'}]
------------------
"""