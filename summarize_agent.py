import json

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, Header
from fastapi.responses import StreamingResponse
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from langchain.tools import tool
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import MessagesState, StateGraph
from pydantic import BaseModel
from typing_extensions import Annotated, TypedDict

system_msg = (
    "You are an assistant who only provides the complete summary of text. "
    "Always trim the summary to use  length provided "
)

agent = create_agent(model="openai:gpt-5.5", system_prompt=system_msg,name="summarize_agent")
