from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI
from langchain_core.prompts import PromptTemplate  
import os
load_dotenv()  # Load environment variables from .env file


def main():
    print("Hello from langchain-course!")

if __name__ == "__main__":
    main()
