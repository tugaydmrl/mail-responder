from mail_responder.email_classification import EmailClassification


# TODO: call client.messages.parse() with CLASSIFICATION_PROMPT and EmailClassification
# Docs: https://platform.claude.com/docs/en/build-with-claude/structured-outputs
def classify_email(email_text: str) -> EmailClassification:
    raise NotImplementedError("classify_email is not implemented yet")
