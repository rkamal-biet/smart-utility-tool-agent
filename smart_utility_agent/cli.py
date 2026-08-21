from langchain_core.messages import HumanMessage, AIMessage, ToolMessage

from .graph import utility_agent


def ask(question: str):
    result = utility_agent.invoke({
        "messages": [HumanMessage(content=question)]
    })

    print("User :", question)

    # walk through the messages and show which tool(s) got called, if any
    for msg in result["messages"]:
        if isinstance(msg, AIMessage) and msg.tool_calls:
            for call in msg.tool_calls:
                print(f"  ⚙ tool called: {call['name']}({call['args']})")
        if isinstance(msg, ToolMessage):
            print(f"  → tool result: {msg.content}")

    final_message = result["messages"][-1]     # the last message is always the final answer
    print("Agent:", final_message.content)
    print("-" * 70)

    return result


if __name__ == "__main__":
    import sys

    question = " ".join(sys.argv[1:]) or "Hi! What kinds of things can you help me with?"
    ask(question)
