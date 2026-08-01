import os
from dotenv import load_dotenv

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Add it to your .env file."
    )

# Gemini/LangChain reads this environment variable
os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY


# --------------------------------------------------
# Chunk Configuration
# --------------------------------------------------

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


# --------------------------------------------------
# Embedding Model
# --------------------------------------------------

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# --------------------------------------------------
# Chat Model
# --------------------------------------------------

CHAT_MODEL = "gemini-3.1-flash-lite"

TEMPERATURE = 0.2