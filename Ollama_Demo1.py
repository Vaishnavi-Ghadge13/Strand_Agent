
from strands import Agent
from strands.models.ollama import OllamaModel
from strands_tools import file_read, file_write


ollama_model = OllamaModel(
    model_id="llama3.2:latest", # Make sure this is the model you downloaded from Ollama
    host="http://localhost:11434",
    params={
        "max_tokens": 2048,  
        "temperature": 0.7,
        "top_p": 0.9,       
    },
)


#Instruction********************** (role, rules)
system_prompt = "You are a an agent which can read and write files to current directory"

# Create the agent with tools+Prompt+model
local_agent = Agent(
    system_prompt=system_prompt, # Define a system Prompt
    model=ollama_model,
    tools=[file_read, file_write],  # Add your custom tools here
)

#User query or the instruction
local_agent("Create a file named test123.md with the text: 'Hello, this is a demo file.'")

