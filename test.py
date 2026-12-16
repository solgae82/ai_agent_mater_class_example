from langchain_community.chat_message_histories import ChatMessageHistory


# get_user_chat() 분석
user_chats = {}

def get_user_chat(session_id):
    print("전달된 session_id: ", session_id)
    if session_id not in user_chats:
        user_chats[session_id] = ChatMessageHistory()

    return user_chats[session_id]


history1 = get_user_chat("user1")
history2 = get_user_chat("user2")

print(user_chats)
"""
{'user1': InMemoryChatMessageHistory(messages=[]), 'user2': InMemoryChatMessageHistory(messages=[])}
"""

print(history1 is history2) # False
print(history1 is get_user_chat("user1")) # True

# ChatMessageHistory = InMemoryChatMessageHistory 별칭
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

print(ChatMessageHistory is InMemoryChatMessageHistory) # True