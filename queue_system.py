from collections import deque
from typing import Optional, List
from datetime import datetime

from models import PrintRequest
from errors import EmptyQueueError


class Queue:
    """FIFO queue for print requests."""

    def __init__(self) -> None:
        self._items: deque[PrintRequest] = deque()

    def enqueue(self, item: PrintRequest) -> None:
        self._items.append(item)

    def dequeue(self) -> PrintRequest:
        if not self._items:
            raise EmptyQueueError("Print queue is empty.")
        return self._items.popleft()

    def peek(self) -> Optional[PrintRequest]:
        return self._items[0] if self._items else None

    def __len__(self) -> int:
        return len(self._items)

    def to_list(self) -> List[PrintRequest]:
        return list(self._items)


class PrintQueueManager:
    """High-level simulation of a printer job queue."""

    def __init__(self) -> None:
        self.queue = Queue()

    def submit_print(self, filename: str, pages: int, submitted_at: Optional[datetime] = None) -> str:
        submitted_at = submitted_at or datetime.now()
        req = PrintRequest(filename=filename, pages=pages, submitted_at=submitted_at)
        self.queue.enqueue(req)
        return f"Added {filename} to print queue"

    def process_next(self) -> str:
        request = self.queue.dequeue()
        return f"Printing {request.filename}..."
