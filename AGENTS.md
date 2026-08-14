<!-- bmad:context -->
<!-- Verified 2026-08-14 against 5675665. Managed by BMad project context; edits inside this block are replaced on refresh. Keep anything that must be preserved outside the markers. -->

## Queue and Stack Simulation

Bilingual Python coursework project with CLI and Tkinter interfaces for queue and stack simulations. Tests import project-root modules directly.

## Where things are

- CLI entrypoint: `main.py`; graphical interface: `gui.py`; queue behavior: `queue_system.py`; stack behavior: `stack_system.py`; tests: `tests/`.

## Running and verifying

- Run tests from the repository root with the root directory importable; running pytest from another directory can fail to resolve `queue_system`.

## Known pitfalls

- Preserve the distinction between queue and stack behavior when editing either interface: print jobs are FIFO, browser navigation is LIFO.

<!-- /bmad:context -->
