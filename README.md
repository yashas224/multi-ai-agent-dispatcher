# Multi AI Agent - Dispatcher Pattern

A multi-agent AI system built with LangGraph and LangChain that follows the dispatcher pattern to route user requests to the most relevant agents. This project shows how specialized agents can collaborate effectively in a coordinated and efficient way.



## Overview

First, the agent retrieval step is invoked to find the most relevant agents for the user’s request. It analyzes the query, selects the most suitable agents, and passes only the relevant context to the supervisor. This keeps the workflow focused, efficient, and cost-effective.

This project includes a dispatcher layer for AI agents. It receives a user query, identifies which agents are relevant, and sends the task to the right agent or agents for execution. The design helps keep the system modular, scalable, and cost-efficient.

This project shows how multi-agent systems can be built in a simple and understandable way. It is useful for creating AI platforms where different agents can coexist, collaborate, and handle specific tasks more effectively.

![](assets/trace/architecture_multi_agent.png)


## Product Demo

## Langsmith Trace:
Main Trace showing various components 
![](assets/trace/trace-main.png)

## Features

- Central workflow managed through a graph-based structure
- Agent definitions stored in the agents folder
- Intelligent agent retrieval before task execution
- Supervisor-based coordination for relevant agents only
- Reduced context overload by avoiding unnecessary agent loading
- Easy to extend with new agents and capabilities

## Tech Stack

This project is built using:

- LangGraph for creating the agent workflow and graph-based execution flow
- LangChain for building and orchestrating the AI agents
- Chroma Vector Store for storing and retrieving agent-related documents and metadata
- FastAPI for exposing the application and handling requests


## Project Structure

- agents: Contains all agent manifests in YAML files, defining each agent’s name, description, capabilities, and module information.
- multi_agent.py: The main graph and orchestration flow of the system.
- agent retrieval logic: Responsible for understanding the user query and selecting the most relevant agents.
- supervisor logic: Coordinates the selected agents and decides how the task should be handled.
- dispatcher tool: Executes the chosen agents and helps dispatch the work efficiently.

## Key Components

### 1. Agent Retrieval
The agent retrieval step analyzes the incoming user query and finds the agents that are most suitable for the request. This helps avoid sending the full agent context to the supervisor and keeps the system more efficient.

### 2. Supervisor
The supervisor receives the relevant agents and manages the workflow. It acts as the control point for deciding how the request should be processed.

### 3. Dispatcher Tool
The dispatcher tool is responsible for executing the selected agents and routing the task to the appropriate workflow path.

### Agent Registry

The system also builds an AGENT_REGISTRY, which stores the available agents in memory. This registry helps the dispatcher quickly access agent information and makes it easier to manage and reuse agents during execution.

## AI Sub Agents

### Research Agent
The research agent is designed to search the web for information and return the results directly. It is useful for finding current and relevant information from the internet.

### Summarizer Agent
The summarizer agent is used to turn long text into a concise summary. It focuses on producing a short and clear version of the provided content.

### Translator Agent
The translator agent helps convert text from one language to another. It is used when a task requires translation support.


## Summary

The Multi AI Agent Dispatcher is a lightweight example of an AI orchestration system where specialized agents work together to solve user requests more efficiently and intelligently.

## Execution
```
uv sync
uv run fastapi run multi_agent.py 

```
