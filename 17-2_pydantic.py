from langchain_core.tools import tool
from pydantic import BaseModel , Field

# pydantic : py + pedantic (파이썬 + 꼼꼼하게 따지는(유효성))
class SearchInput(BaseModel): 
    query: str  # 기본 설정
    top_k: int = 5 # 기본 설정

class WeatherArgs(BaseModel): 
    city: str = Field(description="도시 이름")
    units: str = Field(description="섭씨 또는 화씨", default="섭씨")

@tool(args_schema=WeatherArgs) # WeatherArgs 를 랭체인 tool변환 후 입력 데이터의 스키마로 사용
def get_weather_units(city, units="썹씨"): 
    """해당 도시에서 주로 사용하는 온도 단위를 반환합니다."""
    return f"{city} (은/는) 주로 {units} 단위를 사용합니다."

print(get_weather_units.invoke({"city": "서울"})) # 썹씨(x), 섭씨(o, 스키마에 설정된게 우선)
"""서울 (은/는) 주로 섭씨 단위를 사용합니다."""

# 테스트 
args = WeatherArgs(city="전주")
print(args.model_dump()) # {'city': '전주', 'units': '섭씨'}