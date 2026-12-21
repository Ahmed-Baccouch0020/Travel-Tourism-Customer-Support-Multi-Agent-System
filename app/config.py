from pathlib  import Path
from dotenv import load_dotenv
import os
from functools import lru_cache
from langchain_openai import ChatOpenAI
ROOT=Path(__file__).resolve().parent()

load_dotenv(ROOT/'.env')

@lru_cache(maxsize=1)
def get__llm():
    return ChatOpenAI(model=os.getenv('OPENAI_MODEL','gpt-4o-mini'),temperature=0,timeout=60)
