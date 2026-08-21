# message classes - same as the Simple Tool Agent example
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage

# StateGraph = the graph itself, MessagesState = a ready-made state that just holds a list of messages
from langgraph.graph import StateGraph, MessagesState, START, END

# ToolNode = a node that knows how to run whichever tool the LLM asked for
# tools_condition = a ready-made router: "did the LLM ask for a tool, or not?"
from langgraph.prebuilt import ToolNode, tools_condition

from .config import llm
from .tools import tools

# tools list to bind with llm
llm_with_tools = llm.bind_tools(tools)

# a short system message so the LLM knows its role and is reminded to
# always prefer a tool over guessing - this is on top of what each
# tool's own docstring already tells it
system_message = SystemMessage(
    content=(
        "You are a Smart Utility Assistant. You have tools for calculations, "
        "unit conversions, date/time, word counting and looking up facts about "
        "Indian cities. Always use the right tool instead of guessing or doing "
        "maths yourself. If the question does not need any tool (like a simple "
        "greeting), just answer directly without calling a tool."
    )
)


def agent_node(state: MessagesState):
    # pass the system message + whatever conversation has happened so far
    response = llm_with_tools.invoke([system_message] + state["messages"])
    return {
        "messages": [response]
    }


# create tool node - this node knows how to actually run whichever tool
# the LLM asked for, using the tool_calls it produced
tool_node = ToolNode(tools)

# StateGraph object - orchestrates the whole flow
builder = StateGraph(MessagesState)

# add the agent node -> this is the LLM with tools bound to it
builder.add_node("agent", agent_node)

# add the tools node -> this is what actually executes a tool
builder.add_node("tools", tool_node)

# START always goes to the agent first
builder.add_edge(START, "agent")

# conditional edge: tools_condition looks at the agent's last message.
# if it contains a tool_call -> go to "tools"
# if it doesn't            -> go to END (this is our "Tool Required? No -> Direct Answer" path)
builder.add_conditional_edges("agent", tools_condition)

# once a tool has run, always go back to the agent so it can read the
# tool's result and either call another tool or write the final answer
builder.add_edge("tools", "agent")

# compile it into a runnable agent
utility_agent = builder.compile()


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
