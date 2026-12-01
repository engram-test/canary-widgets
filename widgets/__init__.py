"""Widgets and their validated prices."""

from pydantic import BaseModel, field_validator


class Widget(BaseModel):
    kind: str
    quantity: int

    @field_validator("quantity")
    @classmethod
    def positive(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("quantity must be positive")
        return value
