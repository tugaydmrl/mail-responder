from groq import BadRequestError, Groq

from mail_responder.classification_prompt import CLASSIFICATION_PROMPT
from mail_responder.email_classification import EmailClassification


def classify_email(email_text: str) -> EmailClassification:
    client = Groq()
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            temperature=0,
            reasoning_effort="high",
            messages=[
                {"role": "system", "content": CLASSIFICATION_PROMPT},
                {"role": "user", "content": email_text},
            ],
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "EmailClassification",
                    "schema": EmailClassification.model_json_schema(),
                    "strict": True,
                },
            },
        )
        content = response.choices[0].message.content
        if not content:
            raise ValueError(
                "Model returned empty content. Please check the model response."
            )
        return EmailClassification.model_validate_json(content)
    except BadRequestError as err:
        if "json_validate_failed" not in str(err):
            raise
        print(f"BadRequestError: {err}")
        return EmailClassification(
            needs_human=True, category="other", urgency="high", order_number=None
        )
