

# Just an example of using creating your custom tool

from strands import Agent, tool
from strands.models.ollama import OllamaModel
import json

# Ollama
ollama_model = OllamaModel(
  model_id="llama3.2:1b",
  host="http://localhost:11434"

)

@tool
def word_count(text: str) -> int:     #custom tool word_count
    """Count words in text.

    This docstring is used by the LLM to understand the tool's purpose.
    """
    return len(text.split())

system_prompt = """
You are an assistant. When calling the tool 'word_count', always pass the FULL user sentence as the `text` argument,
including punctuation. Do not extract or shorten the sentence.
"""
agent = Agent(system_prompt=system_prompt, model=ollama_model, tools=[word_count])

response = agent("Please count the words in: How many words are in this sentence?")

#  #Save response into a JSON file in current directory
# with open("response.json", "w") as f:
#     json.dump({"response": str(response)}, f, indent=4)

# print("Response stored in response.json")


print("Response:", response)

# Save to Demo4.txt (append mode)
with open("Demo4.txt", "a", encoding="utf-8") as f:
    f.write(f"Query: Please count the words in: How many words are in this sentence?\n")
    f.write(f"Response: {response}\n")
    f.write("-" * 50 + "\n")