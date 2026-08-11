import operator
from pydantic import BaseModel, Field
from langchain.messages import AnyMessage
from typing_extensions import Annotated, TypedDict

class Output(BaseModel):
    candidate_agent_names: list[str]


class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    candidate_agent_names: list[str]
