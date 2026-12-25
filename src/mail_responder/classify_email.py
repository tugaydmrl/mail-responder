from mail_responder.email_classification import EmailClassification


# TODO: call client.chat.completions.create() with CLASSIFICATION_PROMPT and EmailClassification
# Docs: https://console.groq.com/docs/structured-outputs
def classify_email(email_text: str) -> EmailClassification:
    raise NotImplementedError("classify_email is not implemented yet")
