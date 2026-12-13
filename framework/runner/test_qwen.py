from ollama import chat
from framework.config.models import QWEN_35

response = chat(
    model=QWEN_35,
    messages=[
        {
            "role": "user",
            "content": "Explain me what does 1 + 1?"
        }
    ]
)

print(response.message.content)