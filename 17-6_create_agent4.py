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

result = agent.invoke({"messages":[{"role":"user", "content": "랭체인이란 무엇인가요?"}]})


# 도구 선택 한게 없음 , tool_calls 확인
for message in result["messages"]:
    print(type(message).__name__)

    if hasattr(message, "tool_calls"):
        print(message.tool_calls)
"""
HumanMessage
AIMessage
[]
"""

 

print(result["messages"][-1].content)
"""
[{'id': 'rs_09457f5ebca9cb6e006b2611dba70087d0b59e5a790830b934', 
'summary': [], 
'type': 'reasoning', 'content': [], 
'encrypted_content': '엄청긴 암호 문자열'}, 
{'type': 'text', 
'text': '랭체인(LangChain)은 **대규모 언어 모델(LLM)을 활용한 애플리케이션을 만들기 위한 개발 프레임워크**입니다. 
모델을 외부 데이터나 도구와 연결하고, 여러 작업을 순서대로 실행하도록 구성하는 데 도움을 줍니다.\n\n
예를 들어 랭체인으로 다음과 같은 기능을 만들 수 있습니다.\n\n
- 문서나 사내 데이터에 근거해 답하는 챗봇\n
- 웹 검색이나 데이터베이스 조회를 수행하는 AI 에이전트\n
- 대화 기록을 기억하며 응답하는 서비스\n
- 여러 단계를 거쳐 정보를 수집하고 요약하는 작업 흐름\n\n

랭체인 자체가 언어 모델은 아닙니다. OpenAI나 Anthropic 같은 모델을 **연결하고 활용하는 틀**에 가깝습니다.', 
'annotations': [], 'id': 'msg_09457f5ebca9cb6e006b2611dbb2fc87d08b83e5ff092fff3b', 'phase': 'final_answer'}]
"""
