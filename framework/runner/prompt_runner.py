from ollama import chat

MODEL = "hf.co/unsloth/Qwen3.5-9B-GGUF:Q4_K_M"


def run_prompt(prompt: str) -> str:
    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content


if __name__ == "__main__":
    result = run_prompt(
        "Explain software testing in one paragraph."
    )

    print(result)