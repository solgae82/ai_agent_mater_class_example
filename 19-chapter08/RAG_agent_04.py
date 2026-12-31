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

# result = search_docs.invoke({
#     "query": "객체 지향 프로그래밍이란?"
# })

# print(type(result)) # <class 'str'>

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

query = "객체 지향 프로그래밍이란?"

messages = [{"role": "user", "content": query}]

result = agent.invoke({"messages": messages})

print(result["messages"][-1].content) 
"""
[{'type': 'text', 
'text': '객체 지향 프로그래밍(OOP)은 **데이터와 그 데이터를 다루는 기능(메서드)을 객체로 묶어 프로그램을 만드는 방식**입니다.\n\n
예를 들어 `자동차` 객체에는 `색상`이나 `속도` 같은 데이터와 `가속하기`, `멈추기` 같은 기능을 함께 담을 수 있습니다. 
객체를 만드는 틀은 **클래스**, 그 틀로 만든 각각의 대상은 **객체**라고 합니다.\n\n
객체 지향 프로그래밍은 코드를 재사용하고 관리하기 쉽게 해 주며, 대표적인 개념으로 **캡슐화, 상속, 다형성**이 있습니다.', 
'annotations': [], 'id': 'msg_063d28f7a307be46006b351eedc79887d09930711a02a51272', 'phase': 'final_answer'}]
"""

print("---------전체 진행 상황 보기---------")
for msg in result["messages"]: 
    print(type(msg).__name__)
    print(msg.content)
    print("--------------")

"""
---------전체 진행 상황 보기---------
HumanMessage
객체 지향 프로그래밍이란?
--------------
AIMessage
[{'arguments': '{"query":"객체 지향 프로그래밍 OOP 정의 클래스 객체 캡슐화 상속 다형성 설명"}', 
'call_id': 'call_3625fa03a9e24f6a96f2aa7075f21369', 
'name': 'search_docs', 'type': 'function_call', 
'id': 'fc_063d28f7a307be46006b351ee9926087d08079635470118436', 'status': 'completed'}]
--------------
ToolMessage
파이썬 기초 개념
---
OOP (Object-Oriented Programming)
정의: 객체 지향 프로그래밍(OOP)은 데이터와 그 데이터에 관련된 함수(메서드)를 하나의 "객체"로 묶어 표현하는 방식입니다.
설명: Python은 OOP를 지원하며, 클래스와 객체를 사용해 코드를 재사용성 높이고 유지보수를 용이하게 만듭니다.
---

---
Polymorphism (다형성)
정의: 다형성은 같은 인터페이스를 사용해 다양한 형태의 객체를 처리하는 능력을 의미합니다.
설명: Python에서는 같은 이름의 메서드가 다양한 클래스에서 다르게 동작할 수 있습니다.
---
Encapsulation (캡슐화)

설명: 같은 클래스에서 여러 개의 인스턴스를 생성할 수 있으며, 각 인스턴스는 고유한 상태를 가질 수 있습니다.
---
Inheritance (상속)
정의: 상속은 클래스의 속성과 메서드를 다른 클래스가 물려받아 사용할 수 있게 하는 기능입니다.
설명: Python에서 클래스는 다른 클래스의 기능을 상속받아 확장하거나 수정할 수 있습니다.
---
--------------
AIMessage
[{'type': 'text', 
'text': '객체 지향 프로그래밍(OOP)은 **데이터와 그 데이터를 다루는 기능(메서드)을 객체로 묶어 프로그램을 만드는 방식**입니다.\n\n
예를 들어 `자동차` 객체에는 `색상`이나 `속도` 같은 데이터와 `가속하기`, `멈추기` 같은 기능을 함께 담을 수 있습니다. 
객체를 만드는 틀은 **클래스**, 그 틀로 만든 각각의 대상은 **객체**라고 합니다.\n\n
객체 지향 프로그래밍은 코드를 재사용하고 관리하기 쉽게 해 주며, 대표적인 개념으로 **캡슐화, 상속, 다형성**이 있습니다.', 
'annotations': [], 'id': 'msg_063d28f7a307be46006b351eedc79887d09930711a02a51272', 'phase': 'final_answer'}]
--------------
"""

# 이번 실습에서 우리가 직접 작성하지 않은 로직을 생각해 봐.
# - 질문의 의도를 파악하는 로직
# - 검색 도구의 사용 여부를 결정하는 로직
# - 검색어를 재구성하는 로직
# - 검색 결과에서 필요한 내용을 선별하는 로직
# - 최종 답변을 구성하는 로직
# 이 모든 것을 LLM이 수행했어.