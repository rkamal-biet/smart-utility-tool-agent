from smart_utility_agent.graph import ask

# Example query 1 - should call the calculator tool
ask("Calculate 18% GST on ₹74,500.")

# Example query 2 - should call the convert_units tool
ask("Convert 15 kilometers into miles.")

# Example query 3 - should call the word_counter tool
ask(
    "How many words are present in this paragraph? "
    "'LangGraph makes it simple to build agents that can decide when to use tools and when to answer directly.'"
)

# Example query 4 - should call the calculator tool again
ask("What will ₹50,000 become after adding 12%?")

# Example query 5 - should call the current_datetime tool
ask("Tell me today's date.")

# Bonus - should call the lookup_city_info tool (our predefined dataset)
ask("Tell me about Bengaluru - which state is it in and what is it known for?")

# No tool needed - a plain greeting should be answered directly
ask("Hi! What kinds of things can you help me with?")
