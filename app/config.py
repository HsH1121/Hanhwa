# app/config.py
import os

from dotenv import load_dotenv

from app.prompts import load_prompt

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "gpt-6-luna")
REASONING_EFFORT = os.getenv("REASONING_EFFORT", "none")
MAX_OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", "500"))
SYSTEM_PROMPT = load_prompt("system", company="에이랩 주식회사")