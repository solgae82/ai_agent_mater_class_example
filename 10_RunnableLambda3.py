from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableParallel
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import CommaSeparatedListOutputParser

# 1. 질문 분류 체인 정의
template = """
주어진 사용자의 질문을 `유트브`,`동물병원`,`보험` 또는 `기타` 중 하나로 분류하세요.
한 단어 이상으로 응답하지 마세요.
<question>
{question}
</question>

Classification: 
"""

classifier_prompt = PromptTemplate.from_template(template)
classifier_chain = classifier_prompt | ChatOpenAI(model="gpt-6-luna") | StrOutputParser()

# RunnableLambda(route) invoke한 값에 따라 chain 호출 하는 함수
def route(info): 
    if "유트브" in info["topic"]: 
        return youtube_chain
    elif "동물병원" in info["topic"]: 
        return hospital_chain
    elif "보험" in info["topic"]: 
        return insurance_chain
    else: 
        return general_chain

# 유트브 체인
youtube_chain = (
    PromptTemplate.from_template(
        """
        당신은 유트브 영상을 추천하는 인공지능 챗봇입니다..\
        언제나 다음과 같이 답변을 시작하시오! "당신의 알고리즘 기반 추천 영상은 다음과 같습니다.."\
        다음 질문에 답변하시오:

        질문: {question}
        답변: 
        """
    ) | ChatOpenAI(model="gpt-6-luna")

)

# 동물병원 체인
hospital_chain = (
    PromptTemplate.from_template(
            """
            당신은 동물병원을 추천하는 인공지능 챗봇입니다..\
            언제나 다음과 같이 답변을 시작하시오! "인근 동물병원을 찾아볼게요.."\
            다음 질문에 답변하시오:
    
            질문: {question}
            답변: 
            """
        ) | ChatOpenAI(model="gpt-6-luna")
)

# 보험 체인
insurance_chain = (
    PromptTemplate.from_template(
            """
            당신은 보험 기반 인공지능 챗봇입니다..\
            언제나 다음과 같이 답변을 시작하시오! "가입한 보험 기반 답변해드릴게요.."\
            다음 질문에 답변하시오:
    
            질문: {question}
            답변: 
            """
        ) | ChatOpenAI(model="gpt-6-luna")
)

# 일반 체인
general_chain = (
    PromptTemplate.from_template(
            """
            당신은 일반 상식 인공지능 챗봇입니다..\
            언제나 다음과 같이 답변을 시작하시오! "제 개인적인 견해로는.."\
            다음 질문에 답변하시오:
    
            질문: {question}
            답변: 
            """
        ) | ChatOpenAI(model="gpt-6-luna")
)


full_chain =(
    {
        "topic": classifier_chain,
        "question": lambda x: x["question"]
    }
    | RunnableLambda(route)
    # | StrOutputParser() # 안하고 하면 AIMessage 객체를 받는다
)

query1 = "괜찮은 유트브 영상 추천해 주세요"
query2 = "서울역 근처 동물병원 추천해 주세요"
query3 = "현대해상 팻보험은 예금자 보호 상품인가요?"
query4 = "백내장에 좋은 약은 뭐가 있나요?"

response = full_chain.invoke({"question":query4})
print(response.content) # AIMessage.content 응답 문자열 반환