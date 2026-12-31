from pathlib import Path

from mail_responder.email_classification import EmailClassification
from mail_responder.evaluation_result import EvaluationResult


def load_evaluation_results() -> dict[int, EmailClassification]:
    path = Path("results/evaluation.jsonl")
    if not path.exists():
        return {}
    lines = path.read_text(encoding="utf-8").splitlines()
    results = [EvaluationResult.model_validate_json(line) for line in lines]
    return {result.id: result.actual for result in results}
