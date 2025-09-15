
from strands import Agent
from strands.models.ollama import OllamaModel
from strands_tools import file_read, file_write, http_request

# Configure the Ollama model
ollama_model = OllamaModel(
    model_id="llama3.2:latest",
    host="http://localhost:11434",
    max_tokens=2048,
    temperature=0.7,
    top_p=0.9,
)


system_prompt = """
Weather Information
    - You can make HTTP requests to any public weather API.
    - For India, you can use the Open-Meteo API: https://api.open-meteo.com
    - Process and display weather forecast data for requested locations.
"""



# Create the agent with tools
local_agent = Agent(
    system_prompt=system_prompt, # Define a system Prompt
    model=ollama_model,
    tools=[http_request],  #custom tool
)


local_agent(
    "Please get the current weather in Delhi, India using this API: "
    "https://api.open-meteo.com/v1/forecast?latitude=28.6139&longitude=77.2090&current_weather=true"
)