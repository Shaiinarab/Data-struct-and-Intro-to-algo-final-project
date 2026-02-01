import sys
from typing import List

from queue_system import PrintQueueManager
from stack_system import BrowserBackSimulator
from errors import CommandError, EmptyQueueError, EmptyStackError
from utils.parsing import parse_command


WELCOME = (
    "Queue & Stack Simulation\n"
    "Commands:\n"
    "  PRINT <filename> <pages>\n"
    "  PROCESS\n"
    "  OPEN <url> [title]\n"
    "  BACK\n"
    "Type Ctrl-D (Unix) or Ctrl-Z then Enter (Windows) to exit.\n"
)


def handle_line(line: str, pqm: PrintQueueManager, browser: BrowserBackSimulator) -> str:
    cmd, args = parse_command(line)
    if cmd == "PRINT":
        filename, pages = args
        return pqm.submit_print(filename, pages)
    elif cmd == "PROCESS":
        return pqm.process_next()
    elif cmd == "OPEN":
        url, title = args
        return browser.open(url, title)
    elif cmd == "BACK":
        return browser.back()
    else:
        # unreachable due to parser validation
        raise CommandError("Unsupported command.")


def run(stdin: List[str] = None) -> None:
    pqm = PrintQueueManager()
    browser = BrowserBackSimulator()
    if stdin is None:
        print(WELCOME)
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                result = handle_line(line, pqm, browser)
                print(result)
            except (CommandError, EmptyQueueError, EmptyStackError, ValueError) as e:
                print(f"Error: {e}")
    else:
        # Batch mode for testing or piping
        for line in stdin:
            if not line.strip():
                continue
            try:
                result = handle_line(line, pqm, browser)
                print(result)
            except (CommandError, EmptyQueueError, EmptyStackError, ValueError) as e:
                print(f"Error: {e}")


if __name__ == "__main__":
    run()
