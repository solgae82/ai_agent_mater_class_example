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

result = agent.invoke({"messages":[{"role":"user", "content": "미국은 어떤 온도 단위를 주로 사용하나요?"}]})

for message in result["messages"]:
    print(type(message).__name__)

    if hasattr(message, "tool_calls"):
        print(message.tool_calls)
"""
HumanMessage
AIMessage
[{'name': 'get_weather_units', 'args': {'city': '미국(워싱턴 D.C.)', 'units': '섭씨'}, 
'id': 'call_61a26356784647a5a6e8f083fc98c153', 
'type': 'tool_call'}]
ToolMessage
AIMessage
[]
"""

print(result["messages"][-1].content)
"""
HumanMessage : 미국은 어떤 온도 단위를 주로 사용하나요?
AIMessage : [{'arguments': '{"city":"미국","units":"섭씨"}', 'call_id': 'call_ebf53af5246c43d0b347ae36315fe740', 'name': 'get_weather_units', 'type': 'function_call', 'id': 'fc_09d2fa312644cda5006b260b99151487d0ae4f929bba226b2d', 'status': 'completed'}]
ToolMessage : 미국 (은/는) 주로 섭씨 단위를 사용합니다.
AIMessage : [{'id': 'rs_09d2fa312644cda5006b260b9a9b7087d0900023961c9403c7', 'summary': [], 'type': 'reasoning', 'content': [], 
'encrypted_content': '엄청 긴 암호...'}, 
{'type': 'text', 
'text': '미국에서는 일상적으로 **화씨(°F)**를 주로 사용합니다. 다만 과학·의료 등 일부 분야에서는 섭씨(°C)도 씁니다.', 
'annotations': [], 'id': 'msg_09d2fa312644cda5006b260b9aeb3487d0824eae14013c5fd6', 'phase': 'final_answer'}]
"""
