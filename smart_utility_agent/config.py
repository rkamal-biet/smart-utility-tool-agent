# env setup
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "smart utility tool agent"

# llm brain
from langchain_openai import ChatOpenAI

model_name = os.getenv("MODEL_NAME")
temperature = float(os.getenv("TEMPERATURE"))
llm = ChatOpenAI(model_name=model_name, temperature=temperature)
