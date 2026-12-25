from typing import Literal

from pydantic import BaseModel, ConfigDict


class EmailClassification(BaseModel):
    model_config = ConfigDict(extra="forbid")

    needs_human: bool
    order_number: str | None
    category: Literal["shipping", "billing", "returns", "advice", "stock", "other"]
    urgency: Literal["low", "medium", "high"]
