from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

model = ChatOpenAI(model="gpt-6-luna")

agent = create_agent(
    model=model,
    system_prompt="당신은 도움이 되는 AI 어시스턴트입니다. 사용자의 질문에 정확하게 답하세요."
)


"""
create_agent()로 생성한 에이전트의 기본 호출 규약

1. 입력 데이터는 dict 형태
2. "messages"는 정해진 키 (임의 변경 불가)
3. messages의 값은 메시지 리스트
4. role과 content는 메시지의 정해진 필드명
5. 반환 데이터는 messages를 포함하는 dict
6. 최종 응답은 result["messages"][-1].content

※ 기본 에이전트 구조를 기준으로 함.
※ invoke() 자체의 규약이 아닌 Agent의 입력/출력 규약임.
"""

result = agent.invoke({"messages":[{"role":"user", "content": "5 x 12는?"}]})

print(result)
"""
{
  "messages": [
    "content=",
    "5 x 12는?",
    "additional_kwargs=",
    {},
    "response_metadata=",
    {},
    "id=",
    "a7e3b127-51d7-4e5b-a2fb-e0e792be949d",
    ")",
    "content=",
    "60입니다.",
    "additional_kwargs=",
    {
      "refusal": null
    },
    "response_metadata=",
    {
      "token_usage": {
        "completion_tokens": 21,
        "prompt_tokens": 38,
        "total_tokens": 59,
        "completion_tokens_details": {
          "accepted_prediction_tokens": 0,
          "audio_tokens": 0,
          "reasoning_tokens": 9,
          "rejected_prediction_tokens": 0,
          "text_tokens": null
        },
        "prompt_tokens_details": {
          "audio_tokens": 0,
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "image_tokens": null,
          "text_tokens": null
        }
      },
      "model_provider": "openai",
      "model_name": "gpt-6-luna",
      "system_fingerprint": null,
      "id": "chatcmpl-EwfkTeJLMDZqGldMrgVzfdiiHYvIo",
      "service_tier": "default",
      "finish_reason": "stop",
      "logprobs": null
    },
    "id=",
    "lc_run--01a28c6b-eefd-71dc-80b1-548bee4a4156-0",
    "tool_calls=",
    [],
    "invalid_tool_calls=",
    [],
    "usage_metadata=",
    {
      "input_tokens": 38,
      "output_tokens": 21,
      "total_tokens": 59,
      "input_token_details": {
        "audio": 0,
        "cache_read": 0,
        "cache_creation": 0
      },
      "output_token_details": {
        "audio": 0,
        "reasoning": 9
      }
    },
    ")"
  ]
}
"""
print(result["messages"][-1].content) # 60입니다.
