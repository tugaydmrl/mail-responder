from pydantic import BaseModel

from mail_responder.email_classification import EmailClassification


class EvaluationResult(BaseModel):
    id: int
    actual: EmailClassification
