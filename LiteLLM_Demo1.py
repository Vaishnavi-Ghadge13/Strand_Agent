from strands import Agent
from strands.models.litellm import LiteLLM
from strands_tools import file_read, file_write

# Configure LiteLLM (instead of Ollama)
litellm_model = LiteLLM(
    model="gemini-1.5-flash",   # You can also use "gemini-1.5-flash" or other supported models
    params={
        "max_tokens": 2048,
        "temperature": 0.7,
        "top_p": 0.9,
        "stream": True,
    },
)

# Instruction / role prompt
system_prompt = "You are an agent which can read and write files to the current directory"

# Create the agent with tools + prompt + model
local_agent = Agent(
    system_prompt=system_prompt,
    model=litellm_model,
    tools=[file_read, file_write],
)

# User query (instruction)
local_agent("can you create a test123.md file, with the content about current temperature?")
