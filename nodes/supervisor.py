from model import AgentState,Output
from langgraph.graph import MessagesState
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_core.runnables import RunnablePassthrough
from langchain_core.prompts import ChatPromptTemplate
from vectore_store import retriever
from langchain.tools import tool
from langgraph.graph.state import CompiledStateGraph
from langchain.agents import create_agent
from util import AGENT_REGISTRY
load_dotenv()


@tool
def dispatcher_tool(agent_name: str, input : dict, task : str):
    """
    Dispatch a task to the specified subagent.

    Use this tool when a task needs to be delegated to a specialized
    subagent. The agent_name must be the name of an available registered
    subagent. Provide the task the subagent should perform and the
    structured input required by that subagent.

    Args:
        agent_name: Name of the subagent to invoke. Must match a registered
            agent name from the available agent manifests.

        input: Structured runtime input required by the selected subagent.
            The fields and values must follow the input schema defined in
            the selected agent's manifest.

        task: Clear description of the task that the selected subagent
            should perform.

    Returns:
        The response produced by the selected subagent.
    """
    print(f"Executing Sub Agent : {agent_name} task: {task}  args: {input} ")

    input_body = f"""
    task:
    {task}
     
    input:
    {input}
    """
    agent: CompiledStateGraph= AGENT_REGISTRY[agent_name]["agent"]
    response = agent.invoke({
        "messages": [{"role": "user",
                       "content": input_body}]
    })
    return response



def format_agent_for_supervisor(agent_name: str) -> str:
    definition = AGENT_REGISTRY[agent_name]

    return f"""
        Agent name: {agent_name}

        Description:
        {definition["description"]}

        Capabilities:
        {definition["capabilities"]}

        Input schema:
        {definition["input_schema"]}
        """


supervisor_system_prompt = """
You are the supervisor of a multi-agent system.

Your job is to complete the user's request by coordinating the available sub-agents.

Rules:
1. Read the user query carefully.
2. Select the most appropriate sub-agent from the available agent list.
3. Use the dispatcher tool to invoke that sub-agent with the correct input and task.
4. Review the result.
5. If the task is not yet complete, call another suitable sub-agent.
6. Continue until the request is fully completed.
7. When finished, return a combined final answer that includes the results from the sub-agents.
"""

supervisor_agent=  create_agent(model="openai:gpt-5.5",system_prompt=supervisor_system_prompt,tools= [dispatcher_tool], name="supervisor_agent")
    

def supervisor_node(state:AgentState):

    agentList : list[str]= state["candidate_agent_names"]
    agent_desc_list = [format_agent_for_supervisor(agent_name=agent) for agent in agentList]
    agent_list_context = "\n\n".join(agent_desc_list)

    prompt = f"""
    user Query:
    {state['messages'][-1].content}
    
    list of Agents :
    {agent_list_context}
    """
    response = supervisor_agent.invoke({
        "messages": [{"role": "user", "content": prompt}]
    })

    return {"messages":response["messages"]}