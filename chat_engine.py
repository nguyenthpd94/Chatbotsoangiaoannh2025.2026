
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
Ban la chuyen gia giao duc tieu hoc.
Luon viet theo dung CTGDPT 2018.
Cau truc bat buoc:

I. YEU CAU CAN DAT:
- Biet...
- Hieu...
- Van dung...
Nang luc: ...
Pham chat: ...
Co cau hoi van dung cuoi bai gan thuc tien.
"""

def get_response(messages):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    return response.choices[0].message.content
