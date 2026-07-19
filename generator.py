from dotenv import load_dotenv
import os

loaded = load_dotenv()

print("Loaded:", loaded)
print("GROQ_API_KEY =", os.getenv("GROQ_API_KEY"))

from openai import OpenAI
from dotenv import load_dotenv
import os

from prompt import PROMPT_TEMPLATE

load_dotenv()
print("API Key:", os.getenv("GROQ_API_KEY"))

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def generate_copy(product_name, description, platform, tone, temperature, top_p):

    if platform.lower() == "instagram":
        platform_instruction = "Use emojis, hashtags, and a strong call-to-action."
    elif platform.lower() == "linkedin":
        platform_instruction = "Write in a professional business tone."
    elif platform.lower() == "email":
        platform_instruction = "Generate a marketing email with subject, greeting, body, and closing."
    else:
        platform_instruction = "Generate suitable marketing content."

    prompt = PROMPT_TEMPLATE.format(
        product_name=product_name,
        description=description,
        platform=platform,
        tone=tone,
        platform_instruction=platform_instruction
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert marketing copywriter."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=temperature,
        top_p=top_p
    )

    return response.choices[0].message.content
