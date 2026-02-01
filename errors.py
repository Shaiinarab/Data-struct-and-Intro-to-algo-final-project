class EmptyQueueError(Exception):
    """Raised when attempting to process an empty print queue."""


class EmptyStackError(Exception):
    """Raised when attempting to navigate back on an empty stack."""


class CommandError(Exception):
    """Raised when a user command is invalid or malformed."""
