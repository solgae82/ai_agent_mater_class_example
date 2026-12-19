from langchain_core.tools import tool

""" tools 사용법 """

@tool
def greet(name): 
    """사용자의 이름을 받아 인사합니다."""
    return f"안녕 {name}"

print(greet.invoke({"name":"철수"})) # 안녕 철수
print(greet.name) # greet
print(greet.description) # 사용자의 이름을 받아 인사합니다.


@tool("math_calculator")
def calculator(expression: str) -> str: 
    """수학 계산이 필요할때만 사용하세요."""
    return str(eval(expression))

print(calculator.name) # math_calculator
print(calculator.description) # 수학 계산이 필요할때만 사용하세요.
print(calculator.invoke({"expression": "2 + 3 * 4"})) # 14

@tool("math_calculator2", description="표현식(문자열)을 계산하여 반환")
def calculator2(expression: str) -> str: 
    """수학 계산이 필요할때만 사용하세요."""
    return str(eval(expression))

print(calculator2.name) # math_calculator2
print(calculator2.description) # 표현식(문자열)을 계산하여 반환
print(calculator2.invoke({"expression": "2 + 3 * 5"})) # 17

def greet(name): 
    """사용자의 이름을 받아 인사합니다."""
    return f"안녕 {name}"

print(type(greet)) # <class 'function'>

greet_tool = tool(greet)

print(type(greet_tool)) # <class 'langchain_core.tools.structured.StructuredTool'>

print(greet_tool.invoke({"name": "철수"})) # 안녕 철수