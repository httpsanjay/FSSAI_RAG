
from deepagents import create_deep_agent
from langchain_ollama import ChatOllama

from tools import search_documentation
from prompts import (
    SUBAGENT_DELEGATION_INSTRUCTIONS,
    CHUNK_ANALYST_INSTRUCTIONS,
    RAG_WORKFLOW_INSTRUCTIONS,
)

# 1. Initialize the model
llm = ChatOllama(
    model="llama3.1",
    base_url="http://127.0.0.1:11434",
    temperature=0,
)

# 2. Register the retrieval tool
tools = [search_documentation]

# 3. Configure the chunk analyst
chunk_analyst = {
    "name": "chunk-analyst",
    "description": (
        "Analyzes one retrieved FSSAI documentation chunk. "
        "Extracts relevant regulations, requirements, limits, "
        "conditions, exceptions, and source information."
    ),
    "system_prompt": CHUNK_ANALYST_INSTRUCTIONS,
}

# 4. Configure the main agent's instructions
MAX_CONCURRENT_ANALYSTS = 3

delegation_prompt = SUBAGENT_DELEGATION_INSTRUCTIONS.replace(
    "{max_concurrent_analysts}",
    str(MAX_CONCURRENT_ANALYSTS),
)

main_system_prompt = f"""
{RAG_WORKFLOW_INSTRUCTIONS}

{delegation_prompt}

IMPORTANT IMPLEMENTATION DETAILS:
- search_documentation returns retrieved document chunk TEXT.
- It does not return filesystem paths.
- Do not use read_file to access retrieved chunks.
- Give each independent chunk's text to the chunk-analyst
  in its task description.
- Delegate independent chunk analyses using the task tool.
- Do not invent source URLs or regulatory requirements.
- Base the final answer on retrieved documentation and analyst reports.
"""

# 5. Create the Deep Agent
agent = create_deep_agent(
    model=llm,
    tools=tools,
    system_prompt=main_system_prompt,
    subagents=[chunk_analyst],
)

# 6. Run the agent
def run_agent():

    print("\n================================")
    print("       FSSAI AI AGENT             ")
    print("================================")

    while True:

        query = input("\nYou: ").strip()

        if query.lower() in ["exit", "quit"]:
            print("Agent stopped.")
            break

        if not query:
            continue

        try:
            result = agent.invoke({
                "messages": [
                    {
                        "role": "user",
                        "content": query,
                    }
                ]
            })

            final_message = result["messages"][-1]

            print("\nAgent:")
            print(final_message.content)

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    run_agent()
