import json
from pathlib import Path

from mail_responder.labeled_email import LabeledEmail


def load_labeled_emails() -> list[LabeledEmail]:
    emails_json = Path("data/emails.json").read_text(encoding="utf-8")
    return [LabeledEmail.model_validate(item) for item in json.loads(emails_json)]
