
from dotenv import load_dotenv
from langgraph.graph import StateGraph
from model import AgentState
from nodes.agent_retrival import agent_retrival
from nodes.supervisor import supervisor_node
from util import add_agents
from vectore_store import vector_store
from langgraph.graph import StateGraph, END
from langchain.messages import HumanMessage
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()
load_dotenv()
add_agents(vector_store)

agent_builder = StateGraph(AgentState)
agent_builder.add_node("agent_retrival",agent_retrival)
agent_builder.add_node("supervisor_node",supervisor_node)

agent_builder.set_entry_point("agent_retrival")

agent_builder.add_edge("agent_retrival","supervisor_node")

agent_builder.add_edge("supervisor_node",END)

graph = agent_builder.compile()

graph.get_graph().draw_mermaid_png(output_file_path="graph.png")


# messages = [HumanMessage(content="Give me summary of AI tech in INDIA")]

# response = graph.invoke({
#     "messages":messages
# })

# print(response["messages"][-1].content)




class UserRequest(BaseModel):
    message: str


@app.post("/chat")
def chat(user_req:UserRequest):
    response = graph.invoke({
    "messages":user_req.message
    })
    return response["messages"][-1].content