from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory

# 사용자별 대화 관리

user_chats = {} # 사용자별 대화를 저장하는 딕셔너리

def get_user_chat(session_id): 
    if session_id not in user_chats: 
        user_chats[session_id] = ChatMessageHistory()

    return user_chats[session_id]

# runnable 객체 구성
prompt = ChatPromptTemplate([
    ("system","당신은 각 상황에 대응 가능한 박학다식한 한국어 비서입니다."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

model = ChatOpenAI(model="gpt-6-luna")
output_parser = StrOutputParser()

chain = prompt | model | output_parser

chain_with_session_id = RunnableWithMessageHistory(
    chain,
    get_user_chat,
    input_messages_key="question",
    history_messages_key="history"
)

# 대화 시작 1, {session_id:user1}
question1 = "안녕하세요. 저는 선형 대수가 궁금합니다."
response1 = chain_with_session_id.invoke(
    {"question": question1},
    config={"session_id":"user1"} 
)
print(f"사용자1: {question1}")
print(f"AI: {response1}")
"""
사용자1: 안녕하세요. 저는 선형 대수가 궁금합니다.
AI: 안녕하세요! 선형 대수는 벡터와 행렬을 다루며..(블라블라)
"""

# 대화 시작 2, {session_id:user2}
question2 = "안녕! 나는 자취생을 위한 요리가 궁금해."
response2 = chain_with_session_id.invoke(
    {"question": question2},
    config={"session_id":"user2"} 
)
print(f"사용자2: {question2}")
print(f"AI: {response2}")
"""
사용자2: 안녕! 나는 자취생을 위한 요리가 궁금해.
AI: 안녕! 자취 요리는 **재료를 적게 쓰고, 조리와 설거지가 간단하며,..(블라블라)
"""

# 각 사용자별 대화 구분 검증
common_question ="제가 뭘 물어보려고 했었죠?"

user1_response=chain_with_session_id.invoke(
    {"question": common_question},
    config={"session_id": "user1"}
)
print(f"사용자1: {common_question}")
print(f"AI: {user1_response}")
"""
사용자1: 제가 뭘 물어보려고 했었죠?
AI: 선형 대수가 궁금하다고 하셨지만,..(블라블라)
"""
user2_response=chain_with_session_id.invoke(
    {"question": common_question},
    config={"session_id": "user2"}
)
print(f"사용자2: {common_question}")
print(f"AI: {user2_response}")
"""
사용자2: 제가 뭘 물어보려고 했었죠?
AI: 정확히는 알 수 없지만, **자취생을 위한 간단한 요리나 식단**을 물어보시려던 것 같아요..(블라블라)
"""

# 기타 , 사용자별 결과 출력
print("------- 사용자별 결과 출력 --------")
for key, value in user_chats.items(): 
    print(key,len(value.messages))
    for message in value.messages: 
        speaker = key if "Human" in str(type(message)) else "AI"
        print(f"{speaker}: {message.content}")

    print("-----------")

"""
------- 사용자별 결과 출력 --------
user1: 안녕하세요. 저는 선형 대수가 궁금합니다.
AI: 안녕하세요! 선형 대수는 벡터와 행렬을 다루며..(블라블라)
user1: 제가 뭘 물어보려고 했었죠?
AI: 선형 대수가 궁금하다고 하셨지만,..(블라블라)
-----------
user2: 안녕! 나는 자취생을 위한 요리가 궁금해.
AI: 안녕! 자취 요리는 **재료를 적게 쓰고, 조리와 설거지가 간단하며,..(블라블라)
user2: 제가 뭘 물어보려고 했었죠?
AI: 정확히는 알 수 없지만, **자취생을 위한 간단한 요리나 식단**을 물어보시려던 것 같아요..(블라블라)
"""