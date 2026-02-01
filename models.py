from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass(frozen=True)
class PrintRequest:
    filename: str
    pages: int
    submitted_at: datetime

    def __post_init__(self):
        if self.pages <= 0:
            raise ValueError("Pages must be a positive integer.")


@dataclass(frozen=True)
class Page:
    url: str
    title: Optional[str] = None

    def display_name(self) -> str:
        return self.title if self.title else self.url
