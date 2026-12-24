import os

import certifi
import requests
from dotenv import load_dotenv
from langchain import hub
from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI


def create_agent_executor() -> AgentExecutor:
    load_dotenv()
    os.environ.setdefault("SSL_CERT_FILE", certifi.where())

    openai_api_key = os.getenv("OPENAI_API_KEY")
    tavily_api_key = os.getenv("TAVILY_API_KEY")
    weatherstack_api_key = os.getenv("WEATHERSTACK_API_KEY")
    missing_keys = [
        name
        for name, value in (
            ("OPENAI_API_KEY", openai_api_key),
            ("TAVILY_API_KEY", tavily_api_key),
        )
        if not value
    ]
    if missing_keys:
        raise RuntimeError(
            "Missing required environment variable(s): " + ", ".join(missing_keys)
        )

    search_tool = TavilySearchResults(max_results=3, tavily_api_key=tavily_api_key)
    tools = [search_tool]

    if weatherstack_api_key:

        @tool
        def get_weather_data(city: str) -> str:
            """Fetch current weather information for a city."""
            response = requests.get(
                "https://api.weatherstack.com/current",
                params={"access_key": weatherstack_api_key, "query": city},
                timeout=20,
            )
            response.raise_for_status()
            data = response.json()
            if "current" not in data:
                return "Weather data not found."
            current = data["current"]
            return (
                f"City: {city}\n"
                f"Temperature: {current['temperature']}°C\n"
                f"Weather: {current['weather_descriptions'][0]}\n"
                f"Humidity: {current['humidity']}%"
            )

        tools.append(get_weather_data)

    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0,
        api_key=openai_api_key,
    )
    prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)
    return AgentExecutor(agent=agent, tools=tools, verbose=True)


if __name__ == "__main__":
    executor = create_agent_executor()
    result = executor.invoke(
        {"input": "Find the capital of India and its current weather."}
    )
    print(result["output"])
