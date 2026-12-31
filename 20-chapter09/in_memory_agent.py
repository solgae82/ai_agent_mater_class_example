from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent

model = ChatOpenAI(model="gpt-6-luna")

checkpointer = InMemorySaver()

agent = create_agent(model=model, checkpointer=checkpointer)

# 사용자 식별을 위한 thread_id 설정
user_id = "user_123"

# 'configurable'과 'thread_id' 의 약속된 키 설정
# thread_id : 대화 스레드 식별자
config = {"configurable": {"thread_id": user_id}}

# 1. 첫번째 대화: 이름 정보 제공
query1 = "내 이름은 철수야"
#print(f"사용자: {query1}")

result = agent.invoke(
    {"messages":[{"role":"user", "content": query1}]},
    config # 설정 정보 전달
)
print(f"Agent: {result['messages'][-1].content}") # Agent: 반가워, 철수야!.
print(result)
"""
요약한 출력..
{'messages': [
    HumanMessage(content='내 이름은 철수야', ..), 
    AIMessage(content='반가워, 철수야! 😊', ..)
    ]
}

"""

# 2. 두번째 대화(같은 설정): 이름 묻기
query2 = "내 이름이 뭐야?"

result = agent.invoke(
    {"messages": [{"role":"user", "content": query2}]},
    config # 설정 정보 전달
)

print(f"Agent: {result['messages'][-1].content}") # Agent: 네 이름은 철수야.
print(result)
"""
요약한 출력..
{
    "messages": [
        HumanMessage(content="내 이름은 철수야"),
        AIMessage(content="반가워, 철수야! 😊"),
        HumanMessage(content="내 이름이 뭐야?"),
        AIMessage(content="네 이름은 철수야.")
    ]
}
"""

# 3. 세 번째 대화: 다른 사용자로 설정 (다른 thread_id 사용)
new_user_id ="user_789"
new_config = {"configurable":{"thread_id": new_user_id}}

query3 = "내 이름이 뭐라고 했어?"

result = agent.invoke(
    {"messages":[{"role":"user","content": query3}]},
    new_config
)

print(f"Agent: {result['messages'][-1].content}") # Agent: 아직 이름을 말씀해 주시지 않았어요.
print(result)
"""
요약한 출력..
{'messages': [
    HumanMessage(content='내 이름이 뭐라고 했어?', ..), 
    AIMessage(content='아직 이름을 말씀해 주시지 않았어요.',..)
    ]
}
"""
