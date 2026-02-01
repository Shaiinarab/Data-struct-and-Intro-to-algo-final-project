import pytest
from queue_system import PrintQueueManager
from stack_system import BrowserBackSimulator


@pytest.fixture
def pqm():
    return PrintQueueManager()


@pytest.fixture
def browser():
    return BrowserBackSimulator()
