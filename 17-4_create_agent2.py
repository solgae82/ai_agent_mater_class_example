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

result = agent.invoke({"messages":[{"role":"user", "content": "5 x 12는?"}]})
#print(result)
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
    "121588e5-a1c2-4488-b26d-c82de666dc61",
    ")",
    "content=",
    [
      {
        "id": "rs_00b8d28b68f8d6ce006b260533dafc87d0beab518f841b3d57",
        "summary": [],
        "type": "reasoning",
        "content": [],
        "encrypted_content": "gAAAAABrJgUzP7GPW4M8wOT183RyHWr_g6T6KqhN3qxWnLBVC2TkAFjgHa2pnACdl5XlbyCx9NUbeRV_vs1aAO_rSs8W4SZAYsOPSJbRMkTfH7MmMz_k5qMVfK0JkcfgeRZw5Pw-nO2F29ihqn3mDxw3an3MDlB3e-IpXcreqdLGaItEqg6i8jGza_w8d0E9wuNNa0S2FkNcMTuBPLihdwkRgDXTTmqflT8RubhWbI660pefwD5-OW4yPEzSX6-OLz9wW5BsetDaVqZl_zOMDjho3iu-wNSJ_6mgozb0hLrrl1oNxEcKYRw-OqypNqGpOyObyuUDiIophor_jrHouS1MpFWgndAE2w15vGAJKFsJ7kNZbCVa5Lr40N7d_uxrV09DvnIglfx4F4aX9JPk_-T7Pu9tK-gJgQNYcmUR8JsoUvGI7vkK20RtOW2L5mr_5nSik3l5hSCu0H96QODxs3Mj-c4mipSsGDmDPoTVcpZVX0_anjGyOQJKUHArR8S5mJ8vIKixr1R8qMKbHxBwGMa3zarZ0CHKJ35QmZpGVb91iKWAXsmxPXbQ0LMrFmyvWOEtY4rwMfGGu6g_AkMnVFPGzG49J-_oZ_6MnP3tOI16ntyAipKnur2UGk-950ztrO084hb0DF6Z522xrA4cXW9B9tnz1wVe_qeZ3rcFxQDSnEJOniW1Fwpl7GomJDLNFcn1gSYPhepRYXPpkzdZFcWvfpWzrctAYu8NiolPh3FXd2bjU_QhG2t5cN9s-bmltxGB0pzGrRXKI3OqKgxfZTEL15gg9FWKN_l2iFoxuS7ITVsJbOSnnyNN_b5gm3vs0e-Op9TCBJ4qsZ5S1Gcsoqs6pNWL7WRZyMtywtkb673Ftmy80rvYw-VElbCUH6gT0A7GOvNQTFGG5AYx8jacIzzh3shNjtHGAv8-z-LIVFgS_5tuqETtvgZpiXmrJo2Y0bDsAAUJcUsHHhX9ulT-IVXPEFZf1rBHw01jEzSmWZMGi9ByGVjIPKoDFOcd-J8eNuUE5G1acttDwICBmY2WFaQNgNeK9JEyPUacvuq0Zmj8oF28vCmRFuEqHkkY1XIuEu5XP0xOvzyOnywLsUbGB2cer7qA0dbdlTSIuGH9RHHVFMbr9phKdSfTzc6r2_y1yxcFH1aqAXRiYdFlqVDVMLZEjXmT0xAu4ZYxjkW1UznyViqBZC5ABTGrSPt00rr-Uwe3RjUKl6FYERwN7Heis-naK1iflLhWXEiBnYFvkn4gKLvModgoMYeKG6FJ4yHHDm6L4cgaw9HXIxewHNWQjMjgaY4kIKcLWH1xthvHjh0WNK5B2ut0H6PGFiXZdjYt8EsvGw-_8u06jU1t1ib1BM_QamObWKOKIHA6qPB11Rw9eBfkS7E5Cd6N2p8KrZoXRw5cyTcVQW1KlGgNqJ1JTnLodwuYeTVedphPmdmX8vqW93AqdGzgKuNyqnp3N2UDDi1i2lKDgz9XJxaFE_RKJDGd8DCNnSsUIZjYtQzyrwQ6ZS8gvMVGbWjboYrUkr4xkXFWFk3FIjoEdE29EX5tJAgTsR2NCBKFryjERmgdHTYxpM79gvSRg-EzSsNqlqffhE4BQQsMEvxKQ-Xut1Xq-IXU-pYY1w5GkS5VShp3Y2fek5BU_geM4DIocnDNjM7FyN4FsQNZImBEe76P9SK2xNAAyw_zYujbVK0-Z9EpKgcj4FaOPTbuK25YD3uHLsikf7rMCBTDO0ClSoJryoTcJMFVj1sNmmguqOu4kmjAWCChBP_d7X2aThZ5ewu71t35a1qv1D1c3Kb0TLpYnyPaWS6z1ur7vgHCaS_U3Kq2I26I5cSBWZj-fb2rnJU9F-ByqQm-H2bwMqGwShA6ezrFtPHEqYFHMvAo5cGuKZYAqytbunpTgloVuPR0Uu7H_DcT31woyCTeqzcxCv73WtzU38OjgUJDLCi-lI4gxy549QiUPm19UmbTa3RQVSZ5VCdtHUtHC6pvSTUx1UV1GrzEUWGOWHcBZniQLjOoCrnMT3b-p4LgD8IcyUkYxfONU0-kPofGZ-k9jRuHrh2XU9FVkd4jTbvGzwWufI6DCssFmwagOlW0CZQsEEyMTPZRmAEc9v4IeXAW-12KbGByJLXfQcMo7I089pkcbHsZHqdCtlbAeoTAcAog5Rw403y9vFJnzAVY8AXARoJhEarkuh5lMU5nSyszGYCifVXZ84aSoBtkTHn0Tzm-NUYHoUj8jGPgrbAu1BDugPq0F0-j3ztWqlnot_4exi9NdEreo0mqkDrQYUZMHQ1tbC7Vi_geSiJscKg_UiwdM2rMRgWZLFaWa0AG4iaMzrglCMLC6bzF-WqjMMFElYAwgtvWH2rq34oMFkCis98WfgFhIF5iT_A_vDpMLEf18I9VZJVCNyOZTuCZoltNvckfdqHqCvIAVZkzqJKXMnB3ciAEtw0FWUmk_Nfpn1cURIvyKWI9gpSQNuLnSsXdsKVFH4VLKjRiNbZ6GrqeV2qv-YrtKzeG-No4XQRY0w94dTCOY4PxH-hwqarB_3WXFXWsGgfkkauLppEeD-71WSnZ70IzNtuQRt2zAlqmkp-kYQ5b7AbsxGnkYlNgmupGUR5xt8b5o1CKrORJxTexiT_1W5aq"
      },
      {
        "arguments": "{\"expression\":\"5*12\"}",
        "call_id": "call_095f6ec128ec48f0b1b5674b061725be",
        "name": "math_calculator",
        "type": "function_call",
        "id": "fc_00b8d28b68f8d6ce006b260533f35887d09b7811f6379bbb0d",
        "status": "completed"
      }
    ],
    "additional_kwargs=",
    {},
    "response_metadata=",
    {
      "id": "resp_00b8d28b68f8d6ce006b260533afd887d0ab6668ef8895201a",
      "created_at": 1797653811.0,
      "metadata": {},
      "model": "gpt-6-luna",
      "object": "response",
      "service_tier": "default",
      "status": "completed",
      "model_provider": "openai",
      "model_name": "gpt-6-luna"
    },
    "id=",
    "resp_00b8d28b68f8d6ce006b260533afd887d0ab6668ef8895201a",
    "tool_calls=",
    [
      {
        "name": "math_calculator",
        "args": {
          "expression": "5*12"
        },
        "id": "call_095f6ec128ec48f0b1b5674b061725be",
        "type": "tool_call"
      }
    ],
    "invalid_tool_calls=",
    [],
    "usage_metadata=",
    {
      "input_tokens": 147,
      "output_tokens": 34,
      "total_tokens": 181,
      "input_token_details": {
        "cache_creation": 0,
        "cache_read": 0
      },
      "output_token_details": {
        "reasoning": 11
      }
    },
    ")",
    "content=",
    "60",
    "name=",
    "math_calculator",
    "id=",
    "fcc7db35-7bcf-4665-8e43-803c828ccd25",
    "tool_call_id=",
    "call_095f6ec128ec48f0b1b5674b061725be",
    ")",
    "content=",
    [
      {
        "type": "text",
        "text": "5 × 12 = 60입니다.",
        "annotations": [],
        "id": "msg_00b8d28b68f8d6ce006b2605377e2087d0b9b6996578646865",
        "phase": "final_answer"
      }
    ],
    "additional_kwargs=",
    {},
    "response_metadata=",
    {
      "id": "resp_00b8d28b68f8d6ce006b26053659b487d0a4b19ccf302f8ff4",
      "created_at": 1797653814.0,
      "metadata": {},
      "model": "gpt-6-luna",
      "object": "response",
      "service_tier": "default",
      "status": "completed",
      "model_provider": "openai",
      "model_name": "gpt-6-luna"
    },
    "id=",
    "resp_00b8d28b68f8d6ce006b26053659b487d0a4b19ccf302f8ff4",
    "tool_calls=",
    [],
    "invalid_tool_calls=",
    [],
    "usage_metadata=",
    {
      "input_tokens": 194,
      "output_tokens": 13,
      "total_tokens": 207,
      "input_token_details": {
        "cache_creation": 0,
        "cache_read": 0
      },
      "output_token_details": {
        "reasoning": 0
      }
    },
    ")"
  ]
}
"""

print(result["messages"][-1].content)
"""
[
  {
    "type": "text",
    "text": "5 × 12 = 60입니다.",
    "annotations": [],
    "id": "msg_031d15ae74c7bd9b006b2604c2acf087d098363fdf4da11675",
    "phase": "final_answer"
  }
]
"""
