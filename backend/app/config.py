"""ค่าตั้งค่าทั้งหมดอ่านจาก .env ที่ไฟล์นี้ที่เดียว"""
import os
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL")
