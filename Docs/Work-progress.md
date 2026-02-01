# Work Progress Report
## Queue & Stack Simulation Project

### Phase 1 – Concept & Planning
- Defined project requirements based on Queue and Stack concepts.
- Decided to simulate two real-world systems:
  - Printer job queue (FIFO)
  - Browser back navigation (LIFO)
- Selected Python with OOP and modular design as the implementation approach.

### Phase 2 – Architecture Design
- Split system into clear modules:
  - Core data structures (Queue, Stack)
  - Domain managers (PrintQueueManager, BrowserBackSimulator)
  - Models (PrintRequest, Page)
  - Error handling (custom exceptions)
  - CLI interface
  - GUI interface
- Designed centralized command parsing to validate input before execution.

### Phase 3 – Implementation
- Implemented queue using `collections.deque` for efficiency.
- Implemented stack using Python lists.
- Used immutable dataclasses for predictable and safe data handling.
- Added domain-specific exceptions for invalid operations.
- Developed both CLI (`main.py`) and GUI (`gui.py`) interfaces.

### Phase 4 – Testing
- Implemented unit tests using pytest.
- Tested:
  - FIFO correctness of the print queue
  - LIFO correctness of browser navigation
  - Edge cases (empty queue/stack)
  - Invalid inputs and error handling
- Ensured tests focus on observable behavior, not internal implementation.

### Phase 5 – Documentation & Final Review
- Wrote analytical report and README documentation.
- Reviewed code for clarity, naming consistency, and maintainability.
- Verified GUI usability and error dialogs.

### Current Status
- Core functionality: Complete
- GUI: Complete
- Testing: Complete
- Documentation: Complete
