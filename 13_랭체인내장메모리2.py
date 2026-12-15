from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import MessagesPlaceholder

# 새로운 방식
prompt = ChatPromptTemplate([
    ("system","당신은 친절한 한국어 비서입니다."),
    MessagesPlaceholder(variable_name="chat_history"), # 이전 대화들
    ("human", "{question}")
])

model = ChatOpenAI(model="gpt-6-luna")
output_parser = StrOutputParser()

history = ChatMessageHistory()

# 이전 데모 대화 저장(대화 했다고 치고)
history.add_user_message("안녕하세요, 저희 집 고양이의 이름은 치즈이고, 물고기를 좋아합니다.")
history.add_ai_message("안녕하세요. 물고기를 좋아하는 고양이 치즈를 데리고 계시는군요!")


chain = prompt | model | output_parser

# 새로운 질문
user_question = "그리고 츄르도 좋아합니다."

ai_response = chain.invoke({
    "chat_history": history.messages, # 이전 대화기록
    "question": user_question
})

# 첫번째 응답 확인
print(ai_response)
"""
치즈는 물고기랑 츄르를 둘 다 좋아하는군요! 간식 먹을 때 정말 행복하겠어요.
"""

# 이전 대화 맥락 저장소 추가
history.add_user_message(user_question)
history.add_ai_message(ai_response)

# 저장소 확인
for message in history.messages:
    speaker ="사용자" if "Human" in str(type(message)) else "AI"
    print(f"{speaker}:{message.content}")
"""
사용자:안녕하세요, 저희 집 고양이의 이름은 치즈이고, 물고기를 좋아합니다.
AI:안녕하세요. 물고기를 좋아하는 고양이 치즈를 데리고 계시는군요!
사용자:그리고 츄르도 좋아합니다.
AI:치즈는 물고기랑 츄르를 둘 다 좋아하는군요! 간식 먹을 때 정말 행복하겠어요.
"""

user_question = "우리 고양이가 물고기 말고 또 무엇을 좋아한다고 했었죠?"
ai_response = chain.invoke({
    "chat_history": history.messages,
    "question": user_question
})
print(ai_response)
"""
츄르도 좋아한다고 하셨어요.
"""

# 이전 대화 맥락 저장소 추가
history.add_user_message(user_question)
history.add_ai_message(ai_response)