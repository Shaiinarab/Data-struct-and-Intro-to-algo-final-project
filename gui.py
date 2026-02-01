import tkinter as tk
from tkinter import messagebox

from queue_system import PrintQueueManager
from stack_system import BrowserBackSimulator
from errors import EmptyQueueError, EmptyStackError


class QueueStackGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Queue & Stack Simulation")
        self.geometry("600x400")

        # Systems
        self.pqm = PrintQueueManager()
        self.browser = BrowserBackSimulator()

        # Layout
        self.create_widgets()

    def create_widgets(self):
        # Print Queue Section
        frame_queue = tk.LabelFrame(self, text="Print Queue Manager", padx=10, pady=10)
        frame_queue.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_queue, text="Filename:").grid(row=0, column=0)
        self.filename_entry = tk.Entry(frame_queue)
        self.filename_entry.grid(row=0, column=1)

        tk.Label(frame_queue, text="Pages:").grid(row=0, column=2)
        self.pages_entry = tk.Entry(frame_queue)
        self.pages_entry.grid(row=0, column=3)

        tk.Button(frame_queue, text="PRINT", command=self.handle_print).grid(row=0, column=4, padx=5)
        tk.Button(frame_queue, text="PROCESS", command=self.handle_process).grid(row=0, column=5, padx=5)

        # Browser Section
        frame_browser = tk.LabelFrame(self, text="Browser Back Simulator", padx=10, pady=10)
        frame_browser.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_browser, text="URL:").grid(row=0, column=0)
        self.url_entry = tk.Entry(frame_browser)
        self.url_entry.grid(row=0, column=1)

        tk.Label(frame_browser, text="Title:").grid(row=0, column=2)
        self.title_entry = tk.Entry(frame_browser)
        self.title_entry.grid(row=0, column=3)

        tk.Button(frame_browser, text="OPEN", command=self.handle_open).grid(row=0, column=4, padx=5)
        tk.Button(frame_browser, text="BACK", command=self.handle_back).grid(row=0, column=5, padx=5)

        # Output Section
        self.output_text = tk.Text(self, height=10, wrap="word")
        self.output_text.pack(fill="both", padx=10, pady=10, expand=True)

    def log(self, message: str):
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)

    # Handlers
    def handle_print(self):
        filename = self.filename_entry.get().strip()
        pages = self.pages_entry.get().strip()
        if not filename or not pages.isdigit():
            messagebox.showerror("Error", "Enter valid filename and pages.")
            return
        msg = self.pqm.submit_print(filename, int(pages))
        self.log(msg)

    def handle_process(self):
        try:
            msg = self.pqm.process_next()
            self.log(msg)
        except EmptyQueueError as e:
            messagebox.showwarning("Queue Empty", str(e))

    def handle_open(self):
        url = self.url_entry.get().strip()
        title = self.title_entry.get().strip() or None
        if not url:
            messagebox.showerror("Error", "Enter a valid URL.")
            return
        msg = self.browser.open(url, title)
        self.log(msg)

    def handle_back(self):
        try:
            msg = self.browser.back()
            self.log(msg)
        except EmptyStackError as e:
            messagebox.showwarning("Stack Empty", str(e))


if __name__ == "__main__":
    app = QueueStackGUI()
    app.mainloop()
