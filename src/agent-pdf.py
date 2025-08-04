# src/agent.py

from strands_agents import Agent
from strands_agents.models.ollama import OllamaModel
from strands_tools import calculator  # Just for demo

local_model = OllamaModel(
    model_id="codellama",
    host="http://localhost:11434"
)

agent = Agent(
    model=local_model,
    tools=[calculator]  # Optional
)

# Paste output from extract_text_from_pdf()
pdf_text = """Invoice #: 12345
Date: 2024-07-01
Due Date: 2024-07-10
Amount: $250.00
Client: John Doe"""

response = agent(f"Can you summarize this invoice?\n\n{pdf_text}")
print(response)
