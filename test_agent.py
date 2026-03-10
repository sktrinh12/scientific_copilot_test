from agent import agent
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage, ToolMessage

config = {"configurable": {"thread_id": "scientific_copilot_v1"}, "recursion_limit": 10}

while True:
    question = input("\nAsk a question about the dataset (or 'exit'): ").strip()

    if not question:
        continue
    if question.lower() == "exit":
        break

    try:
        result = agent.invoke(
            {"messages": [("user", question)]}, 
            config=config
        )

        print("\n--- AGENT SESSION ---")
        for msg in result["messages"]:
            if isinstance(msg, SystemMessage):
                continue
            
            # Use specific colors or labels to see who is talking
            if isinstance(msg, HumanMessage):
                print(f"[USER]: {msg.content}")
            
            elif isinstance(msg, AIMessage):
                if msg.content:
                    print(f"\n[AI RESPONSE]: {msg.content}")
                if msg.tool_calls:
                    for tc in msg.tool_calls:
                        print(f"--- 🛠️ Calling: {tc['name']} ---")
            
            elif isinstance(msg, ToolMessage):
                # Print the raw data so you know the tool worked
                print(f"[DATABASE DATA]: {msg.content}")

    except Exception as e:
        print(f"\nAn error occurred: {e}")
