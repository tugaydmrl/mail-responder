import argparse

from mail_responder.classify_email import classify_email


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify a customer support email")
    parser.add_argument("email_text")
    args = parser.parse_args()

    print(classify_email(args.email_text).model_dump_json(indent=2))
