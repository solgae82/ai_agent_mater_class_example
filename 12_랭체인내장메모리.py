from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# 기존 ChatPromptTemplate 복습
prompt = ChatPromptTemplate(
    [
        ("system","당신은 강아지 안구 건강 관련 조언을 해주는 AI 챗봇입니다."),
        ("human","안녕하세요! 저희 집 강아지가 눈을 자주 긁어요"),
        ("ai","그렇군요. 강아지는 몇 살인가요?"),
        ("human","{user_input}")
    ]
)

model = ChatOpenAI(model="gpt-6-luna")
output_parser = StrOutputParser()

# chain = prompt | model | output_parser
# res = chain.invoke({"user_input":"3살이에요"})
# print(res)
"""
3살이군요. 눈을 자주 긁는 건 알레르기나 자극, 눈물길 문제, 각막 상처 등 원인이 다양해서 눈 상태를 확인하는 게 좋아요.
...(블라블라)
한쪽 눈인가요, 양쪽 눈인가요? 충혈이나 눈곱, 눈을 찡그리는 증상도 있나요?
"""

# ChatMessageHistory 새로운 저장소 테스트 
from langchain_community.chat_message_histories import ChatMessageHistory

new_history = ChatMessageHistory()

new_history.add_user_message("안녕하세요. 저희 집 고양이의 이름은 치즈이고, 물고기를 좋아합니다.")
new_history.add_ai_message("안녕하세요 물고기를 좋아하는 고양이 치즈를 데리고 계시는군요!")


print("new_history.messages=>",new_history.messages)
"""
new_history.messages=> [
HumanMessage(content='안녕하세요. 저희 집 고양이의 이름은 치즈이고, 물고기를 좋아합니다.', 
additional_kwargs={}, response_metadata={}), 
AIMessage(content='안녕하세요 물고기를 좋아하는 고양이 치즈를 데리고 계시는군요!'
, additional_kwargs={}, response_metadata={}, tool_calls=[], invalid_tool_calls=[])]
"""

for message in new_history.messages: 
    #print(message.content)
    print(f"{message.type}: {message.content}")
"""
human: 안녕하세요. 저희 집 고양이의 이름은 치즈이고, 물고기를 좋아합니다.
ai: 안녕하세요 물고기를 좋아하는 고양이 치즈를 데리고 계시는군요!
"""


# 새로운 방식 프롬프트 MessagesPlaceholder 테스트
from langchain_core.prompts import MessagesPlaceholder

new_prompt = ChatPromptTemplate([
    ("system","당신은 친철한 한국어 비서입니다.")
    ,MessagesPlaceholder(variable_name="chat_history") # 이전 대화들
    ,("human","{question}")
    
])

# MessagesPlaceholder 테스트
test_messages = new_prompt.format_messages(
     chat_history= new_history.messages,
     question= "새로운 질문 예정"
 )
print(type(test_messages)) #<class 'list'>
print(test_messages)
"""
[SystemMessage(content='당신은 친철한 한국어 비서입니다.', additional_kwargs={}, response_metadata={}), 
HumanMessage(content='안녕하세요. 저희 집 고양이의 이름은 치즈이고, 물고기를 좋아합니다.', additional_kwargs={}, response_metadata={}), 
AIMessage(content='안녕하세요 물고기를 좋아하는 고양이 치즈를 데리고 계시는군요!', additional_kwargs={}, response_metadata={}, tool_calls=[], invalid_tool_calls=[]), 
HumanMessage(content='새로운 질문 예정', additional_kwargs={}, response_metadata={})]
"""

for message in test_messages: 
    print(f"{message.type}: {message.content}")
"""
system: 당신은 친철한 한국어 비서입니다.
human: 안녕하세요. 저희 집 고양이의 이름은 치즈이고, 물고기를 좋아합니다.
ai: 안녕하세요 물고기를 좋아하는 고양이 치즈를 데리고 계시는군요!
human: 새로운 질문 예정
"""

# MessagesPlaceholder 만 독립 테스트
placeholder = MessagesPlaceholder(variable_name="chat_history")

placeholder_messages = placeholder.format_messages(
    chat_history = new_history.messages
)
for message in placeholder_messages: 
    print(f"{message.type}: {message.content}")
"""
human: 안녕하세요. 저희 집 고양이의 이름은 치즈이고, 물고기를 좋아합니다.
ai: 안녕하세요 물고기를 좋아하는 고양이 치즈를 데리고 계시는군요!
"""