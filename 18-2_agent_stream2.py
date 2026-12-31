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


# values — 각 실행 시점의 전체 상태 출력, 내부 보기 (길지만 가치 있다)
from yapf.yapflib.yapf_api import FormatCode

style = {"COLUMN_LIMIT": 50}

for chunk in agent.stream(
    {"messages": messages},
    stream_mode="values"
):
    text, flag = FormatCode(str(chunk), style_config=style)
    print("-------------------------")
    print(text)


"""
-------------------------
{
    'messages': [
        HumanMessage(
            content=
            '5+2를 계산하고, 미국은 어떤 온도 단위를 주로 사용하는지도 알려주세요',
            additional_kwargs={},
            response_metadata={},
            id=
            'b9d00a58-01b0-4537-879c-1afab50d9605'
        )
    ]
}

-------------------------
{
    'messages': [
        HumanMessage(
            content=
            '5+2를 계산하고, 미국은 어떤 온도 단위를 주로 사용하는지도 알려주세요',
            additional_kwargs={},
            response_metadata={},
            id=
            'b9d00a58-01b0-4537-879c-1afab50d9605'
        ),
        AIMessage(
            content=[{
                'arguments':
                '{"expression":"5+2"}',
                'call_id':
                'call_8169923bd4cf4444be248df03298e693',
                'name': 'math_calculator',
                'type': 'function_call',
                'id':
                'fc_01e6488a93f647cc006b365c525e4487d082d1ae6351ac668c',
                'status': 'completed'
            }],
            additional_kwargs={},
            response_metadata={
                'id':
                'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
                'created_at': 1798724690.0,
                'metadata': {},
                'model': 'gpt-6-luna',
                'object': 'response',
                'service_tier': 'default',
                'status': 'completed',
                'model_provider': 'openai',
                'model_name': 'gpt-6-luna'
            },
            id=
            'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
            tool_calls=[{
                'name': 'math_calculator',
                'args': {
                    'expression': '5+2'
                },
                'id':
                'call_8169923bd4cf4444be248df03298e693',
                'type': 'tool_call'
            }],
            invalid_tool_calls=[],
            usage_metadata={
                'input_tokens': 161,
                'output_tokens': 21,
                'total_tokens': 182,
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

-------------------------
{
    'messages': [
        HumanMessage(
            content=
            '5+2를 계산하고, 미국은 어떤 온도 단위를 주로 사용하는지도 알려주세요',
            additional_kwargs={},
            response_metadata={},
            id=
            'b9d00a58-01b0-4537-879c-1afab50d9605'
        ),
        AIMessage(
            content=[{
                'arguments':
                '{"expression":"5+2"}',
                'call_id':
                'call_8169923bd4cf4444be248df03298e693',
                'name': 'math_calculator',
                'type': 'function_call',
                'id':
                'fc_01e6488a93f647cc006b365c525e4487d082d1ae6351ac668c',
                'status': 'completed'
            }],
            additional_kwargs={},
            response_metadata={
                'id':
                'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
                'created_at': 1798724690.0,
                'metadata': {},
                'model': 'gpt-6-luna',
                'object': 'response',
                'service_tier': 'default',
                'status': 'completed',
                'model_provider': 'openai',
                'model_name': 'gpt-6-luna'
            },
            id=
            'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
            tool_calls=[{
                'name': 'math_calculator',
                'args': {
                    'expression': '5+2'
                },
                'id':
                'call_8169923bd4cf4444be248df03298e693',
                'type': 'tool_call'
            }],
            invalid_tool_calls=[],
            usage_metadata={
                'input_tokens': 161,
                'output_tokens': 21,
                'total_tokens': 182,
                'input_token_details': {
                    'cache_creation': 0,
                    'cache_read': 0
                },
                'output_token_details': {
                    'reasoning': 0
                }
            }),
        ToolMessage(
            content='7',
            name='math_calculator',
            id=
            'b92bedf4-a2d6-449f-a3a7-7605f5b1281d',
            tool_call_id=
            'call_8169923bd4cf4444be248df03298e693'
        )
    ]
}

-------------------------
{
    'messages': [
        HumanMessage(
            content=
            '5+2를 계산하고, 미국은 어떤 온도 단위를 주로 사용하는지도 알려주세요',
            additional_kwargs={},
            response_metadata={},
            id=
            'b9d00a58-01b0-4537-879c-1afab50d9605'
        ),
        AIMessage(
            content=[{
                'arguments':
                '{"expression":"5+2"}',
                'call_id':
                'call_8169923bd4cf4444be248df03298e693',
                'name': 'math_calculator',
                'type': 'function_call',
                'id':
                'fc_01e6488a93f647cc006b365c525e4487d082d1ae6351ac668c',
                'status': 'completed'
            }],
            additional_kwargs={},
            response_metadata={
                'id':
                'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
                'created_at': 1798724690.0,
                'metadata': {},
                'model': 'gpt-6-luna',
                'object': 'response',
                'service_tier': 'default',
                'status': 'completed',
                'model_provider': 'openai',
                'model_name': 'gpt-6-luna'
            },
            id=
            'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
            tool_calls=[{
                'name': 'math_calculator',
                'args': {
                    'expression': '5+2'
                },
                'id':
                'call_8169923bd4cf4444be248df03298e693',
                'type': 'tool_call'
            }],
            invalid_tool_calls=[],
            usage_metadata={
                'input_tokens': 161,
                'output_tokens': 21,
                'total_tokens': 182,
                'input_token_details': {
                    'cache_creation': 0,
                    'cache_read': 0
                },
                'output_token_details': {
                    'reasoning': 0
                }
            }),
        ToolMessage(
            content='7',
            name='math_calculator',
            id=
            'b92bedf4-a2d6-449f-a3a7-7605f5b1281d',
            tool_call_id=
            'call_8169923bd4cf4444be248df03298e693'
        ),
        AIMessage(
            content=[{
                'arguments':
                '{"city":"미국","units":"섭씨"}',
                'call_id':
                'call_DOC2RM2X2mn7vxefR2xp9FI4',
                'name': 'get_weather_units',
                'type': 'function_call',
                'id':
                'fc_01e6488a93f647cc006b365c54ffbc87d0a86dcee1977264a2',
                'status': 'completed'
            }],
            additional_kwargs={},
            response_metadata={
                'id':
                'resp_01e6488a93f647cc006b365c5490d087d09d1a9ec62c9dc980',
                'created_at': 1798724692.0,
                'metadata': {},
                'model': 'gpt-6-luna',
                'object': 'response',
                'service_tier': 'default',
                'status': 'completed',
                'model_provider': 'openai',
                'model_name': 'gpt-6-luna'
            },
            id=
            'resp_01e6488a93f647cc006b365c5490d087d09d1a9ec62c9dc980',
            tool_calls=[{
                'name': 'get_weather_units',
                'args': {
                    'city': '미국',
                    'units': '섭씨'
                },
                'id':
                'call_DOC2RM2X2mn7vxefR2xp9FI4',
                'type': 'tool_call'
            }],
            invalid_tool_calls=[],
            usage_metadata={
                'input_tokens': 195,
                'output_tokens': 25,
                'total_tokens': 220,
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

-------------------------
{
    'messages': [
        HumanMessage(
            content=
            '5+2를 계산하고, 미국은 어떤 온도 단위를 주로 사용하는지도 알려주세요',
            additional_kwargs={},
            response_metadata={},
            id=
            'b9d00a58-01b0-4537-879c-1afab50d9605'
        ),
        AIMessage(
            content=[{
                'arguments':
                '{"expression":"5+2"}',
                'call_id':
                'call_8169923bd4cf4444be248df03298e693',
                'name': 'math_calculator',
                'type': 'function_call',
                'id':
                'fc_01e6488a93f647cc006b365c525e4487d082d1ae6351ac668c',
                'status': 'completed'
            }],
            additional_kwargs={},
            response_metadata={
                'id':
                'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
                'created_at': 1798724690.0,
                'metadata': {},
                'model': 'gpt-6-luna',
                'object': 'response',
                'service_tier': 'default',
                'status': 'completed',
                'model_provider': 'openai',
                'model_name': 'gpt-6-luna'
            },
            id=
            'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
            tool_calls=[{
                'name': 'math_calculator',
                'args': {
                    'expression': '5+2'
                },
                'id':
                'call_8169923bd4cf4444be248df03298e693',
                'type': 'tool_call'
            }],
            invalid_tool_calls=[],
            usage_metadata={
                'input_tokens': 161,
                'output_tokens': 21,
                'total_tokens': 182,
                'input_token_details': {
                    'cache_creation': 0,
                    'cache_read': 0
                },
                'output_token_details': {
                    'reasoning': 0
                }
            }),
        ToolMessage(
            content='7',
            name='math_calculator',
            id=
            'b92bedf4-a2d6-449f-a3a7-7605f5b1281d',
            tool_call_id=
            'call_8169923bd4cf4444be248df03298e693'
        ),
        AIMessage(
            content=[{
                'arguments':
                '{"city":"미국","units":"섭씨"}',
                'call_id':
                'call_DOC2RM2X2mn7vxefR2xp9FI4',
                'name': 'get_weather_units',
                'type': 'function_call',
                'id':
                'fc_01e6488a93f647cc006b365c54ffbc87d0a86dcee1977264a2',
                'status': 'completed'
            }],
            additional_kwargs={},
            response_metadata={
                'id':
                'resp_01e6488a93f647cc006b365c5490d087d09d1a9ec62c9dc980',
                'created_at': 1798724692.0,
                'metadata': {},
                'model': 'gpt-6-luna',
                'object': 'response',
                'service_tier': 'default',
                'status': 'completed',
                'model_provider': 'openai',
                'model_name': 'gpt-6-luna'
            },
            id=
            'resp_01e6488a93f647cc006b365c5490d087d09d1a9ec62c9dc980',
            tool_calls=[{
                'name': 'get_weather_units',
                'args': {
                    'city': '미국',
                    'units': '섭씨'
                },
                'id':
                'call_DOC2RM2X2mn7vxefR2xp9FI4',
                'type': 'tool_call'
            }],
            invalid_tool_calls=[],
            usage_metadata={
                'input_tokens': 195,
                'output_tokens': 25,
                'total_tokens': 220,
                'input_token_details': {
                    'cache_creation': 0,
                    'cache_read': 0
                },
                'output_token_details': {
                    'reasoning': 0
                }
            }),
        ToolMessage(
            content='미국 (은/는) 주로 섭씨 단위를 사용합니다.',
            name='get_weather_units',
            id=
            'aef66ec0-ff35-4705-9700-4a5829328e93',
            tool_call_id=
            'call_DOC2RM2X2mn7vxefR2xp9FI4')
    ]
}

-------------------------
{
    'messages': [
        HumanMessage(
            content=
            '5+2를 계산하고, 미국은 어떤 온도 단위를 주로 사용하는지도 알려주세요',
            additional_kwargs={},
            response_metadata={},
            id=
            'b9d00a58-01b0-4537-879c-1afab50d9605'
        ),
        AIMessage(
            content=[{
                'arguments':
                '{"expression":"5+2"}',
                'call_id':
                'call_8169923bd4cf4444be248df03298e693',
                'name': 'math_calculator',
                'type': 'function_call',
                'id':
                'fc_01e6488a93f647cc006b365c525e4487d082d1ae6351ac668c',
                'status': 'completed'
            }],
            additional_kwargs={},
            response_metadata={
                'id':
                'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
                'created_at': 1798724690.0,
                'metadata': {},
                'model': 'gpt-6-luna',
                'object': 'response',
                'service_tier': 'default',
                'status': 'completed',
                'model_provider': 'openai',
                'model_name': 'gpt-6-luna'
            },
            id=
            'resp_01e6488a93f647cc006b365c51e83487d08d0ebd0cb775519d',
            tool_calls=[{
                'name': 'math_calculator',
                'args': {
                    'expression': '5+2'
                },
                'id':
                'call_8169923bd4cf4444be248df03298e693',
                'type': 'tool_call'
            }],
            invalid_tool_calls=[],
            usage_metadata={
                'input_tokens': 161,
                'output_tokens': 21,
                'total_tokens': 182,
                'input_token_details': {
                    'cache_creation': 0,
                    'cache_read': 0
                },
                'output_token_details': {
                    'reasoning': 0
                }
            }),
        ToolMessage(
            content='7',
            name='math_calculator',
            id=
            'b92bedf4-a2d6-449f-a3a7-7605f5b1281d',
            tool_call_id=
            'call_8169923bd4cf4444be248df03298e693'
        ),
        AIMessage(
            content=[{
                'arguments':
                '{"city":"미국","units":"섭씨"}',
                'call_id':
                'call_DOC2RM2X2mn7vxefR2xp9FI4',
                'name': 'get_weather_units',
                'type': 'function_call',
                'id':
                'fc_01e6488a93f647cc006b365c54ffbc87d0a86dcee1977264a2',
                'status': 'completed'
            }],
            additional_kwargs={},
            response_metadata={
                'id':
                'resp_01e6488a93f647cc006b365c5490d087d09d1a9ec62c9dc980',
                'created_at': 1798724692.0,
                'metadata': {},
                'model': 'gpt-6-luna',
                'object': 'response',
                'service_tier': 'default',
                'status': 'completed',
                'model_provider': 'openai',
                'model_name': 'gpt-6-luna'
            },
            id=
            'resp_01e6488a93f647cc006b365c5490d087d09d1a9ec62c9dc980',
            tool_calls=[{
                'name': 'get_weather_units',
                'args': {
                    'city': '미국',
                    'units': '섭씨'
                },
                'id':
                'call_DOC2RM2X2mn7vxefR2xp9FI4',
                'type': 'tool_call'
            }],
            invalid_tool_calls=[],
            usage_metadata={
                'input_tokens': 195,
                'output_tokens': 25,
                'total_tokens': 220,
                'input_token_details': {
                    'cache_creation': 0,
                    'cache_read': 0
                },
                'output_token_details': {
                    'reasoning': 0
                }
            }),
        ToolMessage(
            content='미국 (은/는) 주로 섭씨 단위를 사용합니다.',
            name='get_weather_units',
            id=
            'aef66ec0-ff35-4705-9700-4a5829328e93',
            tool_call_id=
            'call_DOC2RM2X2mn7vxefR2xp9FI4'),
        AIMessage(content=[{
            'id':
            'rs_01e6488a93f647cc006b365c578da487d0bbdc09dd316719a0',
            'summary': [],
            'type':
            'reasoning',
            'content': [],
            'encrypted_content':
            '암호문자열'
        }, {
            'type': 'text',
            'text':
            '5+2는 **7**입니다. 미국에서는 온도를 주로 **화씨(°F)**로 표시합니다.',
            'annotations': [],
            'id':
            'msg_01e6488a93f647cc006b365c57e8b487d082cbf844f64acc5b',
            'phase': 'final_answer'
        }],
                  additional_kwargs={},
                  response_metadata={
                      'id':
                      'resp_01e6488a93f647cc006b365c57099087d0b14f4574e35f8d6b',
                      'created_at': 1798724695.0,
                      'metadata': {},
                      'model': 'gpt-6-luna',
                      'object': 'response',
                      'service_tier': 'default',
                      'status': 'completed',
                      'model_provider': 'openai',
                      'model_name': 'gpt-6-luna'
                  },
                  id=
                  'resp_01e6488a93f647cc006b365c57099087d0b14f4574e35f8d6b',
                  tool_calls=[],
                  invalid_tool_calls=[],
                  usage_metadata={
                      'input_tokens': 249,
                      'output_tokens': 102,
                      'total_tokens': 351,
                      'input_token_details': {
                          'cache_creation': 0,
                          'cache_read': 0
                      },
                      'output_token_details': {
                          'reasoning': 70
                      }
                  })
    ]
}
"""

# values — 각 실행 시점의 객체 기준으로 흐름 보기
for chunk in agent.stream(
    {"messages": messages},
    stream_mode="values"
):
    print("-------------------------")

    for msg in chunk["messages"]:
        print(type(msg).__name__)

"""
-------------------------
HumanMessage
-------------------------
HumanMessage
AIMessage
-------------------------
HumanMessage
AIMessage
ToolMessage
ToolMessage
-------------------------
HumanMessage
AIMessage
ToolMessage
ToolMessage
AIMessage
"""