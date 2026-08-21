# ask() lives in graph.py, not here - this file's only job is to be the
# command-line entry point (`python -m smart_utility_agent.cli "..."`).
#
# Why: if this module defined ask() itself, __init__.py would need to
# `from .cli import ask`, which forces Python to import this file as a
# regular submodule *before* `python -m` gets a chance to run it as
# __main__. That double-import trips runpy's own sys.modules check and
# prints "found in sys.modules ... this may result in unpredictable
# behaviour". Keeping ask() in graph.py means __init__.py never has to
# touch cli.py at all, so the warning can't happen.
from .graph import ask


if __name__ == "__main__":
    import sys

    question = " ".join(sys.argv[1:]) or "Hi! What kinds of things can you help me with?"
    ask(question)
