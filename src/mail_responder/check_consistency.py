import time

from groq import BadRequestError

from mail_responder.classify_email import classify_email
from mail_responder.load_labeled_emails import load_labeled_emails


def check_consistency():
    for mail in load_labeled_emails():
        if mail.id not in [17, 26, 27]:
            continue
        correct = 0
        for _ in range(5):
            try:
                actual = classify_email(mail.text)
                print(f"{mail.id}: expected: {mail.expected}, got: {actual}")

                if actual == mail.expected:
                    correct += 1
            except BadRequestError as err:
                print(f"{mail.id}: BadRequestError: {err}")
            time.sleep(12)
        print(f"{mail.id}: {correct}/5 correct")
