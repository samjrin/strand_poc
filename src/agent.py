from strands import Agent
# from strands_tools import calculator
from strands.models.ollama import OllamaModel

local_model = OllamaModel(
    model_id="llama3",
    host="http://localhost:11434"
)

agent = Agent(
    model=local_model,
    # tools=[calculator]
)

response = agent("Capital of Karnakata")
# response = agent("What is 27 times 14?")
print(response)

# from strands import Agent
# from strands_tools import calculator
# from strands.models.ollama import OllamaModel

# local_model = OllamaModel(
#     model_id="llama3",  # or mistral, codellama, etc.
#     host="http://localhost:11434"
# )

# agent = Agent(
#     model=local_model,
#     tools=[calculator]
# )

# response = agent("What is 27 times 14?")
# print(response)
