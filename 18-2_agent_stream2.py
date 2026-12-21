from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from pydantic import BaseModel , Field

@tool("math_calculator")
def calculator(expression: str) -> str: 
    """수학 계산이 필요할때만 사용하세요."""
    return str(eval(expression))

class WeatherArgs(BaseModel): 
    city: str = Field(description="도시 이름")
    units: str = Field(description="섭씨 또는 화씨", default="섭씨")

@tool(args_schema=WeatherArgs)
def get_weather_units(city, units="섭씨"): 
    """해당 도시에서 주로 사용하는 온도 단위를 반환합니다."""
    return f"{city} (은/는) 주로 {units} 단위를 사용합니다."


model = ChatOpenAI(model="gpt-6-luna")

agent = create_agent(
    model=model,
    tools=[calculator, get_weather_units],
    system_prompt="""
        당신은 도움이 되는 AI 어시스턴트입니다. 사용자의 질문에 정확하게 답하세요.
        상황에 맞는 도구를 반드시 사용하여 답변합니다.
    """
)

# stream 메서드 사용하기
query = "5+2를 계산하고, 미국은 어떤 온도 단위를 주로 사용하는지도 알려주세요"
messages = [{
    "role": "user",
    "content": query
}]

for chunk in agent.stream(
    {"messages": messages},
    stream_mode="values" # 에이전트 진행 상황 단위 스트림 
): 

    if "messages" not in chunk: 
        continue

    lastest_msg = chunk["messages"][-1]

    print("-------------------------")
    if lastest_msg.__class__.__name__ == "AIMessage": 
        
        # 도구 호출 중 (사고 과정, Reasoning)
        if lastest_msg.tool_calls: 
            for tc in lastest_msg.tool_calls: 
                print(f"[Resoning] 도구 호출: {tc['name']}")
                print(f"[Acting] {tc['name']} ({tc['args']})")

        elif lastest_msg.content: 
            print(f"[Finish] {lastest_msg.content}")

    elif lastest_msg.__class__.__name__ == "ToolMessage": 
        print(f"[Observation] {lastest_msg.content}")

"""
-------------------------
-------------------------
[Resoning] 도구 호출: math_calculator
[Acting] math_calculator ({'expression': '5+2'})
[Resoning] 도구 호출: get_weather_units
[Acting] get_weather_units ({'city': 'Washington, D.C.', 'units': '섭씨'})
-------------------------
[Observation] Washington, D.C. (은/는) 주로 섭씨 단위를 사용합니다.
-------------------------
[Finish] [{'id': 'rs_0177f2c690c7a8b5006b2910907bac87d09c94384f5875a78c', 
'summary': [], 'type': 'reasoning', 'content': [], 'encrypted_content': '암호화문자열'}, 
{'type': 'text', 'text': '5+2=7입니다. 미국에서는 온도를 주로 화씨(°F)로 표시합니다.', 
'annotations': [], 'id': 'msg_0177f2c690c7a8b5006b291091449487d0994f45877da5625d', 'phase': 'final_answer'}]
"""

