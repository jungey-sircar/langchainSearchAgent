from venv import create

from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient

tavily = TavilyClient()


@tool
def search(query: str) -> str:
    """
    Tool that searches over internet

    Args:
        query (str): the query to search for

    Returns:
       The search results
    """

    print(f"Searching for: {query}")
    return tavily.search(query=query)


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
tools = [search]

agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchainsos!")
    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Search for three job postings for an AI engineer using langchain in kathmandu on linkedin and list their details"
                )
            ]
        }
    )
    print(result)


if __name__ == "__main__":
    main()
