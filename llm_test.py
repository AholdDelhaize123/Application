import os
import httpx
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables from .env
load_dotenv()

# Get API key
API_KEY = os.getenv("OPENAI_API_KEY")

# Check if API key exists
if not API_KEY:
    raise ValueError("OPENAI_API_KEY not found in .env file")

print("API Key Loaded:", API_KEY[:5], "...")

# Create HTTP client (helps bypass SSL issues in some networks)
client = httpx.Client(verify=False)

# Initialize the LLM
llm = ChatOpenAI(
    base_url="https://genailab.tcs.in/v1",
    model="azure/genailab-maas-gpt-4o-mini",
    api_key=API_KEY,
    http_client=client,
    temperature=0.3
)

print("Sending request to model...")

try:
    response = llm.invoke("Hello, introduce yourself")

    print("\nModel Response:")
    print(response.content)

except Exception as e:
    print("\nError while calling the model:")
    print(e)