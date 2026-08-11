from model import AgentState,Output
from langgraph.graph import MessagesState
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_core.runnables import RunnablePassthrough
from langchain_core.prompts import ChatPromptTemplate
from vectore_store import retriever
load_dotenv()



def agent_retrival(state:AgentState):
    model = init_chat_model("gpt-5.5")
    model=model.with_structured_output(Output)

    system_message="""
    you are an assistant that chooses the list of rigth agents from the Available agent list
    that can be used to answer  the uer  provided user query

    user Query:
    {user_query}

    Agents Available:

    {available_agents}
    """
    template = ChatPromptTemplate(
        [
            ("system", system_message),
        ]
    )

    chain =(
    {
        "user_query":RunnablePassthrough(),
        "available_agents": retriever
    }
    |
    template
    | model
    )
    output: Output = chain.invoke(state["messages"][-1].content)
    return {"candidate_agent_names": output.candidate_agent_names}
