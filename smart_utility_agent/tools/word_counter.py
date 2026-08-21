from langchain_core.tools import tool


@tool
def word_counter(text: str) -> str:
    """Use this tool whenever the user asks how many words, characters or
    sentences are in a piece of text. Never count manually yourself -
    always call this tool and pass the exact text the user gave you.
    """
    words = text.split()                                    # split on whitespace -> list of words
    characters = len(text)                                   # total characters, including spaces
    characters_no_spaces = len(text.replace(" ", ""))         # characters without spaces

    # a rough sentence count - split on . ! ? and drop empty pieces
    rough_sentences = text.replace("!", ".").replace("?", ".").split(".")
    sentences = [s for s in rough_sentences if s.strip()]

    return (
        f"Words: {len(words)}, "
        f"Characters (with spaces): {characters}, "
        f"Characters (without spaces): {characters_no_spaces}, "
        f"Sentences: {len(sentences)}"
    )
