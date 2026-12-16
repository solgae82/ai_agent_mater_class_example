from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory

# RunnableWithMessageHistory 실험 테스트

# 대화 내역 저장소 생성
auto_history = ChatMessageHistory()

# 대화 내역 저장소 객체 반환 함수
def get_chat_history(): 
    return auto_history


# LLM 대신 사용할 테스트 함수
def test_func(data): 
    print("체인에 전달된 데이터:" , data)
    return "테스트 AI 응답"

# 테스트용 체인
from langchain_core.runnables import RunnableLambda
test_chain = RunnableLambda(test_func)


# RunnableWithMessageHistory 객체 정의(대화 내역 관리 기능 추가)

chain_with_history = RunnableWithMessageHistory(
    test_chain,
    get_chat_history,   # 대화 내역 저장소 반환 함수
    input_messages_key="question", # 입력(질문) 키 이름
    history_messages_key="history" # 이전 기록 키 이름
)

# 첫번째 대화
result = chain_with_history.invoke({"question": "첫번째 질문"})
print("반환값1:", result)
"""
체인에 전달된 데이터: {'question': '첫번째 질문', 'history': []}
반환값1: 테스트 AI 응답
"""

# 첫번째 저장소 확인
print("저장소 1번째 대화 내용:")
for message in get_chat_history().messages: 
    print(f"{message.type}: {message.content}")
"""
저장소 1번째 대화 내용:
human: 첫번째 질문
ai: 테스트 AI 응답
"""    

# 두번째 대화
result = chain_with_history.invoke({"question": "두번째 질문"})
print("반환값2:", result)
"""
체인에 전달된 데이터: {'question': '두번째 질문', 
'history': [
HumanMessage(content='두번째 질문', additional_kwargs={}, response_metadata={}), 
AIMessage(content='테스트 AI 응답', additional_kwargs={}, response_metadata={}, tool_calls=[], invalid_tool_calls=[])
]}
반환값2: 테스트 AI 응답
"""

print("저장소 2번째 대화 내용:")
for message in get_chat_history().messages: 
    print(f"{message.type}: {message.content}")
"""
저장소 2번째 대화 내용:
human: 두번째 질문
ai: 테스트 AI 응답
"""