import time

from mail_responder.classify_email import classify_email
from mail_responder.evaluation_result import EvaluationResult
from mail_responder.load_evaluation_results import load_evaluation_results
from mail_responder.load_labeled_emails import load_labeled_emails
from mail_responder.save_evaluation_result import save_evaluation_result


def evaluate_classifier() -> None:
    mails = load_labeled_emails()
    saved = load_evaluation_results()
    correct = {"category": 0, "urgency": 0, "needs_human": 0, "order_number": 0}

    for mail in mails:
        if mail.id in saved:
            actual = saved[mail.id]
        else:
            actual = classify_email(mail.text)
            save_evaluation_result(EvaluationResult(id=mail.id, actual=actual))
            time.sleep(12)

        for key in correct:
            if getattr(actual, key) == getattr(mail.expected, key):
                correct[key] += 1
        if actual == mail.expected:
            print(f"Correctly classified: {mail.id}")
        else:
            print(
                f"Wrongly classified: {mail.id}. Expected: {mail.expected}, Actual: {actual}"
            )

    for field, count in correct.items():
        print(
            f"{field}: {count}/{len(mails)} correct, accuracy: {count / len(mails):.0%}"
        )
