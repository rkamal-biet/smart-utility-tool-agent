from langchain_core.tools import tool

# this is our own small predefined dataset. In a bigger project this could be a
# database or an API response, but for this assignment a plain python dictionary
# is perfectly fine.
city_dataset = {
    "mumbai":    {"state": "Maharashtra", "population_millions": 21.7, "known_for": "Financial capital of India, Bollywood"},
    "delhi":     {"state": "Delhi",       "population_millions": 32.9, "known_for": "National capital, Red Fort, India Gate"},
    "bengaluru": {"state": "Karnataka",   "population_millions": 13.6, "known_for": "Silicon Valley of India, IT hub"},
    "bangalore": {"state": "Karnataka",   "population_millions": 13.6, "known_for": "Silicon Valley of India, IT hub"},
    "hyderabad": {"state": "Telangana",   "population_millions": 10.5, "known_for": "Charminar, biryani, IT hub"},
    "chennai":   {"state": "Tamil Nadu",  "population_millions": 11.5, "known_for": "Marina Beach, automobile industry"},
    "kolkata":   {"state": "West Bengal", "population_millions": 15.3, "known_for": "Howrah Bridge, Durga Puja"},
    "pune":      {"state": "Maharashtra", "population_millions": 7.4,  "known_for": "Education hub, IT parks"},
    "jaipur":    {"state": "Rajasthan",   "population_millions": 4.1,  "known_for": "Pink City, Hawa Mahal, Amber Fort"},
}


@tool
def lookup_city_info(city: str) -> str:
    """Use this tool whenever the user asks a factual question about an
    Indian city - which state it's in, its population, or what it's
    known for. This looks up our own small predefined dataset, it does
    not use your own knowledge - so always call this tool instead of
    answering from memory, even if you think you know the answer.
    """
    key = city.strip().lower()

    if key not in city_dataset:
        available = ", ".join(sorted(c.title() for c in city_dataset))
        return f"'{city}' is not in my dataset. Cities I know about: {available}."

    info = city_dataset[key]
    return (
        f"{city.title()} is in {info['state']}, has a population of about "
        f"{info['population_millions']} million people, and is known for: {info['known_for']}."
    )
