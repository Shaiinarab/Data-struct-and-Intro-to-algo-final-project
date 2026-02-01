from typing import Optional, List

from models import Page
from errors import EmptyStackError


class Stack:
    """LIFO stack for browser pages."""

    def __init__(self) -> None:
        self._items: List[Page] = []

    def push(self, item: Page) -> None:
        self._items.append(item)

    def pop(self) -> Page:
        if not self._items:
            raise EmptyStackError("No pages to go back to.")
        return self._items.pop()

    def peek(self) -> Optional[Page]:
        return self._items[-1] if self._items else None

    def __len__(self) -> int:
        return len(self._items)

    def to_list(self) -> List[Page]:
        return list(self._items)


class BrowserBackSimulator:
    """High-level simulation of browser back navigation using a stack."""

    def __init__(self) -> None:
        self.stack = Stack()

    def open(self, url: str, title: Optional[str] = None) -> str:
        page = Page(url=url, title=title)
        self.stack.push(page)
        return f"Opened {page.display_name()}"

    def back(self) -> str:
        if len(self.stack) <= 1:
            # If empty or only one page, popping would leave no current page.
            # Gracefully handle by raising a specific error.
            raise EmptyStackError("Cannot go back: no previous page.")
        # Pop current
        current = self.stack.pop()
        # Current becomes previous
        previous = self.stack.peek()
        return f"Back to {previous.display_name()}"
