import time

import ollama

from framework.repositories.audit_runs_repository import insert_audit_run

MODEL = "hf.co/unsloth/Qwen3.5-9B-GGUF:Q4_K_M"


def run_audit(prompt: str):

    start = time.time()

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    execution_time = int(
        (time.time() - start) * 1000
    )

    answer = response.message.content

    insert_audit_run(
        prompt=prompt,
        model_name=MODEL,
        response=answer,
        execution_time_ms=execution_time
    )

    return answer