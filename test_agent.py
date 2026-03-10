import asyncio
from agent import get_agent
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage, ToolMessage

async def main():
    agent = await get_agent()
    # Use a fresh thread_id to clear any "algebra" hallucinations from memory
    config = {"configurable": {"thread_id": "scientific_test_v2"}}

    while True:
        question = input("\nAsk a question (or 'exit'): ").strip()
        if not question: continue
        if question.lower() == "exit": break

        try:
            print("Thinking (Model is working)...")
            # Just ONE call to the agent
            result = await agent.ainvoke(
                {"messages": [HumanMessage(content=question)]}, 
                config=config
            )

            for msg in result["messages"]:
                if isinstance(msg, HumanMessage) and msg.content == question:
                    continue
                
                if isinstance(msg, AIMessage):
                    if msg.tool_calls:
                        for tc in msg.tool_calls:
                            print(f"--- 🛠️ AI Calling: {tc['name']}({tc['args']}) ---")
                    if msg.content:
                        print(f"\n[AI RESPONSE]: {msg.content}")
                
                elif isinstance(msg, ToolMessage):
                    print(f"[DATABASE DATA]: {msg.content[:500]}...")
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
