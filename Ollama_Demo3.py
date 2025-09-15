#This is a weather bot that connects an Ollama model to 
# the Strands agent framework, gives it permission to make 
# HTTP requests, and answers your query by calling an API.

from strands import Agent
from strands.models.ollama import OllamaModel
from strands_tools import file_read, file_write, http_request
import logging


#Helps you debug what’s going wrong 
# (e.g., if the model isn’t connecting to Ollama).
#Lets you track agent activity 
# (what tools it’s calling, what requests it’s making).
#Makes your script more transparent and professional.
logging.getLogger("strands").setLevel(logging.INFO)

logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s", 
    handlers=[logging.StreamHandler()]
)


# Configure the Ollama model
ollama_model = OllamaModel(
    model_id="llama3.2:latest", # Make sure this is the model you downloaded from Ollama
    host="http://localhost:11434",
    params={
        "max_tokens": 2048,  # Adjust based on your model's capabilities
        "temperature": 0.7,  # Lower for more deterministic responses, higher for more creative
        "top_p": 0.9,        # Nucleus sampling parameter
        "stream": True,      # Enable streaming responses
    },
)


system_prompt = """
Weather Information
    - You can also make HTTP requests to the National Weather Service API.
    - Process and display weather forecast data for locations in the United States.
"""


local_agent = Agent(
    system_prompt=system_prompt, # Define a system Prompt
    model=ollama_model,
    tools=[http_request],  # Add your custom tools here
)


local_agent("what is the weather in new york?")
