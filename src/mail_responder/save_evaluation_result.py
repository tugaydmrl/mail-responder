from pathlib import Path

from mail_responder.evaluation_result import EvaluationResult


def save_evaluation_result(evaluation: EvaluationResult) -> None:
    path = Path("results/evaluation.jsonl")
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(evaluation.model_dump_json() + "\n")
