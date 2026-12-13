from framework.utils.db import get_connection


def insert_audit_run(
        prompt: str,
        model_name: str,
        response: str,
        execution_time_ms: int
):
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                """
                INSERT INTO audit_runs
                (
                    prompt,
                    model_name,
                    response,
                    execution_time_ms
                )
                VALUES (%s, %s, %s, %s)
                """,
                (
                    prompt,
                    model_name,
                    response,
                    execution_time_ms
                )
            )

        conn.commit()