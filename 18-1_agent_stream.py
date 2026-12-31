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

# 파이썬 코드의 출력 형식을 보기 좋게 정리해 주는 포매터
from yapf.yapflib.yapf_api import FormatCode
style= {"COLUMN_LIMIT": 50} 

# stream 메서드 사용하기
query = "미국은 어떤 온도 단위를 주로 사용하나요?"
messages = [{
    "role": "user",
    "content": query
}]

# updates — 노드별 상태 변경분 출력
for chunk in agent.stream(
    {"messages": messages},
    stream_mode="updates"  
): 
    print("(동작) 첫번째 출력: ")
    for step_name, state in chunk.items():
            print(step_name,":", end="")
    
            for msg in state["messages"]:
                print(type(msg).__name__)
    
            print("-----------")

    # print("(동작) 두번째 출력: ")
    # text, flag = FormatCode(str(chunk), style_config=style)
    # print("--------------------",flag)
    # print(text)

    

"""
(동작) 첫번째 출력: 
model :AIMessage
-----------
tools :ToolMessage
-----------
model :AIMessage
-----------
"""

"""
(동작) 두번째 출력: 
-------------------- True
{
    'model': {
        'messages': [
            AIMessage(
                content=[{
                    'arguments':
                    '{"city":"미국","units":"섭씨"}',
                    'call_id':
                    'call_61dd5b67f5074999a4eea2ebb74c16d5',
                    'name': 'get_weather_units',
                    'type': 'function_call',
                    'id':
                    'fc_03aba6b1844989ab006b290e8ce97c87d0866420cffec1eb2d',
                    'status': 'completed'
                }],
                additional_kwargs={},
                response_metadata={
                    'id':
                    'resp_03aba6b1844989ab006b290e8caee087d0884a0df8d3c8f462',
                    'created_at': 1797852812.0,
                    'metadata': {},
                    'model': 'gpt-6-luna',
                    'object': 'response',
                    'service_tier': 'default',
                    'status': 'completed',
                    'model_provider': 'openai',
                    'model_name': 'gpt-6-luna'
                },
                id=
                'resp_03aba6b1844989ab006b290e8caee087d0884a0df8d3c8f462',
                tool_calls=[{
                    'name': 'get_weather_units',
                    'args': {
                        'city': '미국',
                        'units': '섭씨'
                    },
                    'id':
                    'call_61dd5b67f5074999a4eea2ebb74c16d5',
                    'type': 'tool_call'
                }],
                invalid_tool_calls=[],
                usage_metadata={
                    'input_tokens': 155,
                    'output_tokens': 25,
                    'total_tokens': 180,
                    'input_token_details': {
                        'cache_creation': 0,
                        'cache_read': 0
                    },
                    'output_token_details': {
                        'reasoning': 0
                    }
                })
        ]
    }
}

-------------------- True
{
    'tools': {
        'messages': [
            ToolMessage(
                content=
                '미국 (은/는) 주로 섭씨 단위를 사용합니다.',
                name='get_weather_units',
                id=
                '631eb453-f2bd-42ea-ad00-8bd5b722058f',
                tool_call_id=
                'call_61dd5b67f5074999a4eea2ebb74c16d5'
            )
        ]
    }
}

-------------------- True
{
    'model': {
        'messages': [
            AIMessage(content=[{
                'id':
                'rs_03aba6b1844989ab006b290e8fbc9887d0b9d187a700b313c5',
                'summary': [],
                'type':
                'reasoning',
                'content': [],
                'encrypted_content':
                '엄청긴 문자열'
            }, {
                'type':
                'text',
                'text':
                '미국에서는 일상적인 날씨와 생활 온도를 주로 **화씨(°F)**로 표시합니다. 과학·의료 분야에서는 섭씨(°C)도 사용합니다.',
                'annotations': [],
                'id':
                'msg_03aba6b1844989ab006b290e901a2087d0aa6ff572b92c1765',
                'phase':
                'final_answer'
            }],
                      additional_kwargs={},
                      response_metadata={
                          'id':
                          'resp_03aba6b1844989ab006b290e8ec40087d081718d7f843d22af',
                          'created_at':
                          1797852814.0,
                          'metadata': {},
                          'model': 'gpt-6-luna',
                          'object': 'response',
                          'service_tier':
                          'default',
                          'status': 'completed',
                          'model_provider':
                          'openai',
                          'model_name':
                          'gpt-6-luna'
                      },
                      id=
                      'resp_03aba6b1844989ab006b290e8ec40087d081718d7f843d22af',
                      tool_calls=[],
                      invalid_tool_calls=[],
                      usage_metadata={
                          'input_tokens': 209,
                          'output_tokens': 94,
                          'total_tokens': 303,
                          'input_token_details': {
                              'cache_creation': 0,
                              'cache_read': 0
                          },
                          'output_token_details':
                          {
                              'reasoning': 45
                          }
                      })
        ]
    }
}
"""

