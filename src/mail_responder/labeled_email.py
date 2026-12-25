from pydantic import BaseModel

from mail_responder.email_classification import EmailClassification


class LabeledEmail(BaseModel):
    id: int
    text: str
    expected: EmailClassification
