from langchain_community.tools import YouTubeSearchTool
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

youtube_tool = YouTubeSearchTool()

print(youtube_tool.name)  # youtube_search

model = ChatOpenAI(model="gpt-6-luna")

media_system_prompt = (
    """
    당신은 한국어 미디어 큐레이터입니다.
    질문을 받으면 youtube_search로 최신 영상 정보를 찾고,
    주제에 대해서 간략한 의견을 남겨주세요.
    """
)

media_agent = create_agent(
    model = model,
    tools=[youtube_tool],
    system_prompt=media_system_prompt
)

query = "와인 초보자를 위한 가이드 영상 찾아줘"
messages = [{"role": "user", "content":query}]

for chunk in media_agent.stream(
    {"messages": messages},
    stream_mode="updates",
): 
    print("------------------")
    for step_name, state in chunk.items(): 

        print("********")
        print("step:", step_name)

        # 마지막 메시지 보기
        last_msg = state['messages'][-1]
        print("messages:", last_msg.content)

"""
------------------
********
step: model
messages: [{'arguments': '{"query":"와인 초보자, 5"}', 
'call_id': 'call_e7b26db61c36480ca647bdc3a1aa2658', 
'name': 'youtube_search', 
'type': 'function_call', 
'id': 'fc_02b25490a327c46a006b29174ee83887d09418126ac2a83f6c', 
'status': 'completed'}]
------------------
********
step: tools
messages: [
'https://www.youtube.com/watch?v=SJ86bgH4yfU&pp=ygUQ7JmA7J24IOy0iOuztOyekA%3D%3D', 
'https://www.youtube.com/watch?v=8VZHe_pflu4&pp=ygUQ7JmA7J24IOy0iOuztOyekA%3D%3D', 
'https://www.youtube.com/watch?v=3tejmt47Hkw&pp=ygUQ7JmA7J24IOy0iOuztOyekA%3D%3D', 
'https://www.youtube.com/watch?v=s0zdadP7X-o&pp=ygUQ7JmA7J24IOy0iOuztOyekA%3D%3D', 
'https://www.youtube.com/watch?v=fAbD8tWDDJ0&pp=ygUQ7JmA7J24IOy0iOuztOyekA%3D%3D']
------------------
********
step: model
messages: [{'id': 'rs_02b25490a327c46a006b291752077087d0a88dc21df27b0ad7', 
'summary': [], 
'type': 'reasoning', 
'content': [], 
'encrypted_content': '암호화문자열'}, 
{'type': 'text', 
'text': '와인 초보자용 가이드 영상 후보를 찾아봤어요.\n\n
- [영상 1 보기](https://www.youtube.com/watch?v=SJ86bgH4yfU)\n
- [영상 2 보기](https://www.youtube.com/watch?v=8VZHe_pflu4)\n
- [영상 3 보기](https://www.youtube.com/watch?v=3tejmt47Hkw)\n
- [영상 4 보기](https://www.youtube.com/watch?v=s0zdadP7X-o)\n
- [영상 5 보기](https://www.youtube.com/watch?v=fAbD8tWDDJ0)\n\n
검색 결과에는 영상 제목과 채널 정보가 함께 표시되지 않아, 링크를 열어 초보자 가이드 주제와 맞는지 확인해 주세요. 
처음엔 품종이나 산지보다 **당도·바디감·산도**처럼 맛의 느낌을 설명하는 영상부터 보면 와인을 고르는 데 도움이 됩니다.', 
'annotations': [], 
'id': 'msg_02b25490a327c46a006b291752e15c87d09c414c2432972e1c', 
'phase': 'final_answer'}]
"""