import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from dotenv import load_dotenv


load_dotenv()

llm = ChatOpenAI(
    model = os.getenv("OPENAI_MODEL"),
    temparature = 0
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a financial research synthesis agent.

        Analyze the supplied market research.

        Do not invent market prices or news.
        Distinguish verified facts from missing information.
        Do not execute trades.

        Return:
        - Research assessment: BUY, SELL, HOLD
          or INSUFFICIENT_DATA
        - Supporting evidence
        - Conflicting evidence
        - Missing information
        - Key risks
        """
    ),
    (
        "human",
        """
        Market data: {market_data}

        Technical analysis: {technical_analysis}

        News analysis: {news_analysis}

        Risk analysis: {risk_analysis}
        """
    )
])

decision_chain = llm | prompt

def decision_agent(state):

    response = decision_chain.invoke({
        "market_data": state["market_data"],
        "technical_analysis": state["technical_analysis"],
        "news_analysis": state["news_analysis"],
        "risk_analysis": state["risk_analysis"]
    })

    return {
        "decision": {
            "assessment": response.content
        }
    }