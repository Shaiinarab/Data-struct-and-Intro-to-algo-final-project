from typing import Tuple, List
from errors import CommandError


def tokenize(line: str) -> List[str]:
    return [tok.strip() for tok in line.strip().split() if tok.strip()]


def parse_command(line: str) -> Tuple[str, List[str]]:
    tokens = tokenize(line)
    if not tokens:
        raise CommandError("Empty command.")

    cmd = tokens[0].upper()
    args = tokens[1:]

    # Supported commands:
    # PRINT <filename> <pages>
    # PROCESS
    # OPEN <url> [title...]
    # BACK
    if cmd == "PRINT":
        if len(args) != 2:
            raise CommandError("Usage: PRINT <filename> <pages>")
        filename = args[0]
        try:
            pages = int(args[1])
        except ValueError:
            raise CommandError("Pages must be an integer.")
        return cmd, [filename, pages]
    elif cmd == "PROCESS":
        if args:
            raise CommandError("Usage: PROCESS")
        return cmd, []
    elif cmd == "OPEN":
        if len(args) < 1:
            raise CommandError("Usage: OPEN <url> [title]")
        url = args[0]
        title = " ".join(args[1:]) if len(args) > 1 else None
        return cmd, [url, title]
    elif cmd == "BACK":
        if args:
            raise CommandError("Usage: BACK")
        return cmd, []
    else:
        raise CommandError(f"Unknown command: {cmd}")
