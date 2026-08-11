from langchain_core.documents import Document
from pathlib import Path
from importlib import import_module
import yaml

AGENT_REGISTRY = {}

def manifest_to_search_text(manifest):
    return f"""
Agent: {manifest["name"]}

Description:
{manifest["description"]}

Capabilities:
{", ".join(manifest["capabilities"])}
"""


def populate_agent_registry(data:dict):
    module = import_module(data["module_name"])
    data["agent"] = module.agent
    AGENT_REGISTRY[data["name"]] = data

def add_agents(vector_store):
    base_dir = Path(__file__).resolve().parent
    agents_dir = base_dir / "agents"

    for path in agents_dir.glob("*.yaml"):
        with path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
            new_data = data.copy()
            populate_agent_registry(new_data)
            
            document = Document(
                page_content=manifest_to_search_text(data),
                metadata={"agent": data["name"]},
            )
            vector_store.add_documents(documents=[document])
