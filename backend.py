
import os
import certifi
from dotenv import load_dotenv

load_dotenv()

# =========================
# SSL Configuration
# =========================

os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

# =========================
# Imports
# =========================

from typing import TypedDict, Annotated
import operator
import uuid

import psycopg
from psycopg.rows import dict_row

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.postgres import PostgresSaver

from langchain_core.messages import (
    AnyMessage,
    HumanMessage,
    AIMessage,
    SystemMessage,
)

from langchain_groq import ChatGroq

from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights


# =========================
# Database Configuration
# =========================

def get_database_url():

    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError(
            "DATABASE_URL is missing. "
            "Please add your Render PostgreSQL External Database URL to .env"
        )

    if "sslmode=" not in database_url:
        separator = "&" if "?" in database_url else "?"
        database_url = f"{database_url}{separator}sslmode=require"

    return database_url


# =========================
# Groq API Configuration
# =========================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Please add it to your .env file."
    )


# =========================
# LLM Initialization
# =========================

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3,
    api_key=GROQ_API_KEY
)


# =========================
# Travel State
# =========================

class TravelState(TypedDict):

    messages: Annotated[list[AnyMessage], operator.add]

    user_query: str

    flight_results: str

    hotel_results: str

    itinerary: str

    llm_calls: int


# =========================
# Flight Agent
# =========================

def flight_agent(state: TravelState):

    print("\n[Flight Agent] Searching flights...")

    query = state["user_query"]

    flight_data = search_flights(query)

    return {
        "flight_results": flight_data,

        "messages": [
            AIMessage(content="Flight results fetched successfully.")
        ],

        "llm_calls": state.get("llm_calls", 0) + 1
    }


# =========================
# Hotel Agent
# =======================

def hotel_agent(state: TravelState):

    print("\n[Hotel Agent] Searching hotels...")

    query = f"Best hotels for {state['user_query']}"

    hotel_results = tavily_search(query)

    return {
        "hotel_results": hotel_results,

        "messages": [
            AIMessage(content="Hotel information fetched successfully.")
        ],

        "llm_calls": state.get("llm_calls", 0) + 1
    }


# =========================
# Itinerary Agent
# =========================

def itinerary_agent(state: TravelState):

    print("\n[Itinerary Agent] Creating travel itinerary...")

    prompt = f"""
    Create a complete and practical travel itinerary.

    User Query:
    {state['user_query']}

    Flight Results:
    {state['flight_results']}

    Hotel Results:
    {state['hotel_results']}

    Requirements:

    1. Create a day-by-day travel itinerary.
    2. Suggest popular tourist attractions.
    3. Include recommended activities.
    4. Suggest local food and restaurants.
    5. Consider travel time between locations.
    6. Keep the itinerary budget-friendly.
    7. Provide practical travel suggestions.

    Make the itinerary easy to understand and follow.
    """

    response = llm.invoke([
        SystemMessage(
            content="You are an expert travel planner."
        ),

        HumanMessage(content=prompt)
    ])

    return {
        "itinerary": response.content,

        "messages": [response],

        "llm_calls": state.get("llm_calls", 0) + 1
    }


# =========================
# Final Response Agent
# =========================

def final_agent(state: TravelState):

    print("\n[Final Agent] Generating final travel response...")

    final_prompt = f"""
    Generate the final travel response for the user.

    User Request:
    {state['user_query']}

    Flight Information:
    {state['flight_results']}

    Hotel Information:
    {state['hotel_results']}

    Travel Itinerary:
    {state['itinerary']}

    Format the final answer using these sections:

    1. Trip Summary
    2. Flight Information
    3. Hotel Suggestions
    4. Day-by-Day Itinerary
    5. Estimated Budget
    6. Final Recommendations

    Important Instructions:

    - Be clear and practical.
    - Use proper headings and bullet points.
    - Mention that live flight API may not provide ticket prices
      if pricing is unavailable.
    - Do not invent flight prices or hotel prices.
    - If information is unavailable, clearly mention it.
    - Keep the response useful for real travel planning.
    """

    response = llm.invoke([
        SystemMessage(
            content="You are a professional AI travel booking assistant."
        ),

        HumanMessage(content=final_prompt)
    ])

    return {
        "messages": [response],

        "llm_calls": state.get("llm_calls", 0) + 1
    }


# =========================
# Build LangGraph Workflow
# =========================

graph = StateGraph(TravelState)

# Register agents

graph.add_node("flight_agent", flight_agent)

graph.add_node("hotel_agent", hotel_agent)

graph.add_node("itinerary_agent", itinerary_agent)

graph.add_node("final_agent", final_agent)


# Define workflow

graph.add_edge(START, "flight_agent")

graph.add_edge("flight_agent", "hotel_agent")

graph.add_edge("hotel_agent", "itinerary_agent")

graph.add_edge("itinerary_agent", "final_agent")

graph.add_edge("final_agent", END)


# =========================
# PostgreSQL Checkpointer
# =========================

DATABASE_URL = get_database_url()

_conn = psycopg.connect(
    DATABASE_URL,
    autocommit=True,
    row_factory=dict_row
)

checkpointer = PostgresSaver(_conn)

# Create checkpoint tables if required

checkpointer.setup()

# Compile LangGraph

travel_graph = graph.compile(
    checkpointer=checkpointer
)


# =========================
# Run Travel Agent
# =========================

def run_travel_agent(
    user_input: str,
    thread_id: str | None = None
):

    if not thread_id:

        thread_id = f"user_{uuid.uuid4().hex}"

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    print("\nStarting TripMate AI Travel Planner...")

    result = travel_graph.invoke(

        {
            "messages": [
                HumanMessage(content=user_input)
            ],

            "user_query": user_input,

            "flight_results": "",

            "hotel_results": "",

            "itinerary": "",

            "llm_calls": 0
        },

        config=config
    )

    # Extract final response

    final_answer = result["messages"][-1].content

    return {

        "thread_id": thread_id,

        "answer": final_answer,

        "flight_results": result.get(
            "flight_results", ""
        ),

        "hotel_results": result.get(
            "hotel_results", ""
        ),

        "itinerary": result.get(
            "itinerary", ""
        ),

        "llm_calls": result.get(
            "llm_calls", 0
        )
    }
