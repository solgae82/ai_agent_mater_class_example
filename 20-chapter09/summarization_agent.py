from langgraph.checkpoint.sqlite import SqliteSaver
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
import sqlite3

model = ChatOpenAI(model="gpt-6-luna")

conn = sqlite3.connect("memory.db", check_same_thread=False)
checkpointer = SqliteSaver(conn)

# 요약해주는 미들웨어(model 사용)
summerization_mw = SummarizationMiddleware(
    model = model,
    trigger=[("tokens", 500)], # 메시지의 추정 토근 수가 500이상이면 요약 시도
    keep=("messages",5) # 최근 메시지 5개를 요약하지 않고 유지
)

# 요약 장착 에이전트
agent = create_agent(
    model=model,
    checkpointer=checkpointer,
    middleware=[summerization_mw]   
)

user_id = "user_summary"
config = {"configurable": {"thread_id": user_id}}

queries = [
    "AI의 역사에 대해 간략히 설명해줘.",
    "머신런닝과 딥러닝의 차이점은 뭐야?",
    "트랜스포머 모델의 핵심 원리가 뭐지?",
    "BERT 모델은 어떻게 학습해?",
    "GPT 모델의 특징은 무엇이야?",
    "자연어 처리에서 주로 사용하는 데이터셋에는 어떤 것들이 있어?",
    "AI 윤리 문제에 대해 설명해줄 수 있어?",
    "미래의 AI 기술 발전 방향에 대해 어떻게 생각해?",
    "파이썬 기초 문법에 대해서 알려줄래?",
    "웹 개발에서 프론트엔드와 백엔드의 차이는 뭐야?",
    "데이터베이서의 정규화란 무엇인가?",
    "클라우드 컴퓨팅의 장점은 뭐야?",
    "컨테이너화 기술에 대해 설명해줘",
    "마이크로서비스 아키텍처의 특징은 뭐지?",
    "지금까지 우리가 무슨 이야기를 했는지 요약해줄래?"
]

for index, query in enumerate(queries, 1): 
    print(f"\n[{index}] 사용자: {query}")

    for chunk in agent.stream(
        {"messages": [{"role": "user", "content": query}]},
        config,
        stream_mode="values"
    ):

        messages = chunk["messages"]
        print(f"메시지 갯수: {len(messages)}")

for msg in messages: 
    if "summary" in str(msg).lower(): 
        print(f"\n{msg.content}")

"""
[1] 사용자: AI의 역사에 대해 간략히 설명해줘.
메시지 갯수: 1
메시지 갯수: 2

[2] 사용자: 머신런닝과 딥러닝의 차이점은 뭐야?
메시지 갯수: 3
메시지 갯수: 4

[3] 사용자: 트랜스포머 모델의 핵심 원리가 뭐지?
메시지 갯수: 5
메시지 갯수: 6

[4] 사용자: BERT 모델은 어떻게 학습해?
메시지 갯수: 7
메시지 갯수: 6
메시지 갯수: 7

[5] 사용자: GPT 모델의 특징은 무엇이야?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[6] 사용자: 자연어 처리에서 주로 사용하는 데이터셋에는 어떤 것들이 있어?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[7] 사용자: AI 윤리 문제에 대해 설명해줄 수 있어?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[8] 사용자: 미래의 AI 기술 발전 방향에 대해 어떻게 생각해?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[9] 사용자: 파이썬 기초 문법에 대해서 알려줄래?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[10] 사용자: 웹 개발에서 프론트엔드와 백엔드의 차이는 뭐야?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[11] 사용자: 데이터베이서의 정규화란 무엇인가?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[12] 사용자: 클라우드 컴퓨팅의 장점은 뭐야?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[13] 사용자: 컨테이너화 기술에 대해 설명해줘
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[14] 사용자: 마이크로서비스 아키텍처의 특징은 뭐지?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

[15] 사용자: 지금까지 우리가 무슨 이야기를 했는지 요약해줄래?
메시지 갯수: 8
메시지 갯수: 6
메시지 갯수: 7

Here is a summary of the conversation to date:

## SESSION INTENT
AI·NLP와 프로그래밍·IT 기초 개념을 한국어로 쉽고 간결하게 설명한다.

## SUMMARY
- 이전에 AI 발전, 머신러닝·딥러닝, 트랜스포머의 셀프 어텐션, BERT·GPT, NLP 데이터셋, AI 윤리와 미래를 설명했다.
- AI 윤리의 주요 쟁점은 편향·차별, 개인정보·감시, 설명 가능성, 책임, 허위 정보·악용, 안전성·신뢰성, 일자리·사회적 영향이다. 중요한 결정에는 인간의 검토와 감독이 필요하다.
- 파이썬 기초(출력·변수, 입력, 조건문, 반복문, 리스트·딕셔너리, 함수·`return`)와 들여쓰기의 역할을 예시로 설명했다.
- 프론트엔드는 사용자가 보는 화면, 백엔드는 서버 측 데이터 처리이며, 둘 다 다루는 개발자는 풀스택 개발자다.
- 데이터베이스 정규화는 데이터를 적절히 나누어 중복을 줄이고 일관성을 높이는 과정이며, 고객·주문 분리와 1NF·2NF·3NF를 언급했다.
- 클라우드 컴퓨팅은 인터넷으로 서버·저장 공간 등 컴퓨터 자원을 빌려 쓰는 방식이다. 장점은 초기 비용 절감, 사용량에 따른 확장·축소, 장소·기기 제약 감소, 관리 부담 감소, 백업·복구 편의성이다. 인터넷 연결 의존성 및 보안·비용 관리 필요성도 설명했다.
- 답변은 쉬운 예시와 핵심 요약을 곁들여 간결하게 제공한다.

## ARTIFACTS
없음.

## NEXT STEPS
사용자의 다음 질문에 한국어로 쉽고 간략하게 답한다.
"""