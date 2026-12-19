from langchain_core.tools import tool
from pydantic import BaseModel , Field

class SearchInput(BaseModel): 
    query: str
    top_k: int = 5

class WeatherArgs(BaseModel): 
    city: str = Field(description="도시 이름")
    units: str = Field(description="섭씨 또는 화씨", default="섭씨")

@tool(args_schema=WeatherArgs)
def get_weather_units(city, units="썹씨"): 
    """해당 도시에서 주로 사용하는 온도 단위를 반환합니다."""
    return f"{city} (은/는) 주로 {units} 단위를 사용합니다."

print(get_weather_units.invoke({"city": "서울"})) 
"""서울 (은/는) 주로 섭씨 단위를 사용합니다."""