from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import MessagesPlaceholder

# 대화 내역 저장소 생성
auto_history = ChatMessageHistory()

# 대화 내역 저장소 객체 반환 함수
def get_chat_history(): 
    return auto_history


# 프롬프트 정의
prompt = ChatPromptTemplate([
    ("system","당신은 친절한 한국인 비서입니다."),
    MessagesPlaceholder(variable_name="history"),
    ("human","{question}")
])

# 구성 요소 정의와 체인 생성
model = ChatOpenAI(model="gpt-6-luna")
output_parser = StrOutputParser()

chain = prompt | model | output_parser

# RunnableWithMessageHistory 객체 정의
from langchain_core.runnables.history import RunnableWithMessageHistory

chain_with_message = RunnableWithMessageHistory(
    chain,
    get_chat_history,   # 대화 내역 저장소 반환 함수
    input_messages_key="question", # 입력(질문) 키 이름
    history_messages_key="history" # 이전 기록 키 이름
)

# 첫번째 대화
question1 = "안녕! 내 직업은 영화 감독이야."
response1 = chain_with_message.invoke({"question": question1})
print(f"사용자: {question1}")
print(f"AI: {response1}")
"""
사용자: 안녕! 내 직업은 영화 감독이야.
AI: 안녕하세요! 영화 감독이시군요..(블라블라)
"""

# 두번째 대화 (기억 체크)
question2 = "내 직업 기억해?."
response2 = chain_with_message.invoke({"question": question2})
print(f"사용자: {question2}")
print(f"AI: {response2}")
"""
사용자: 내 직업 기억해?.
AI: 네, 기억해요. 영화 감독이시라고 하셨어요!
"""

print("------------")
print(get_chat_history())
"""
Human: 안녕! 내 직업은 영화 감독이야.
AI: 안녕하세요! 영화 감독이시군요..(블라블라)
Human: 내 직업 기억해?.
AI: 네, 기억해요. 영화 감독이시라고 하셨어요!
"""