import tkinter as tk
from tkinter import messagebox, ttk

from TextBot import Bot


class ChatWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Chatbot")
        self.root.geometry("600x600")

        self.bot = Bot()
        self.bot.load()
        self.bot.learn_starters()
        self.last_response = None

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Chat display
        chat_frame = ttk.Frame(root, padding=10)
        chat_frame.grid(row=0, column=0, sticky="nsew")
        chat_frame.columnconfigure(0, weight=1)
        chat_frame.rowconfigure(0, weight=1)

        self.chat = tk.Text(chat_frame, wrap="word", state="disabled")
        self.chat.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(chat_frame, command=self.chat.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.chat.configure(yscrollcommand=scrollbar.set)

        # Feedback and training buttons
        feedback_frame = ttk.Frame(root, padding=(10, 0, 10, 5))
        feedback_frame.grid(row=1, column=0)

        self.like_button = ttk.Button(
            feedback_frame,
            text="Like",
            command=lambda: self.give_feedback(10),
        )
        self.like_button.pack(side="left", padx=5)

        self.dislike_button = ttk.Button(
            feedback_frame,
            text="Dislike",
            command=lambda: self.give_feedback(-10),
        )
        self.dislike_button.pack(side="left", padx=5)

        self.train_button = ttk.Button(
            feedback_frame,
            text="Self Learn",
            command=self.self_learn,
            state="disabled",
        )
        self.train_button.pack(side="left", padx=5)

        self.set_feedback_enabled(False)

        self.status = ttk.Label(root, text="Send a message to start chatting.")
        self.status.grid(row=2, column=0, pady=(0, 5))

        # Message box and submit button
        input_frame = ttk.Frame(root, padding=(10, 0, 10, 10))
        input_frame.grid(row=3, column=0, sticky="ew")
        input_frame.columnconfigure(0, weight=1)

        self.entry = ttk.Entry(input_frame)
        self.entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.entry.bind("<Return>", self.send_message)

        ttk.Button(
            input_frame,
            text="Submit",
            command=self.send_message,
        ).grid(row=0, column=1)

        self.entry.focus_set()
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def set_feedback_enabled(self, enabled):
        state = "normal" if enabled else "disabled"
        self.like_button.configure(state=state)
        self.dislike_button.configure(state=state)

    def add_message(self, sender, message):
        self.chat.configure(state="normal")
        self.chat.insert("end", sender + ": " + message + "\n\n")
        self.chat.configure(state="disabled")
        self.chat.see("end")

    def send_message(self, event=None):
        message = self.entry.get().strip()
        if not message:
            return

        self.entry.delete(0, "end")
        self.set_feedback_enabled(False)
        self.train_button.configure(state="disabled")
        self.last_response = None

        self.add_message("You", message)
        response = self.bot.get_response(message)

        if not response:
            self.status.configure(
                text="The bot could not respond to that message."
            )
            return

        self.add_message("Bot", response)

        if self.bot.last_question is not None:
            self.bot.learn()
            self.last_response = response
            self.set_feedback_enabled(True)
            self.train_button.configure(state="normal")
            self.status.configure(text="Rate the latest response if you like.")
        else:
            self.status.configure(text="This answer cannot be rated.")

    def self_learn(self):
        question = self.bot.last_question
        response = self.bot.last_response

        if question is None:
            return

        try:
            self.bot.self_train([question], rounds=100)
        finally:
            self.bot.last_question = question
            self.bot.last_response = response

        self.status.configure(text="Self-learning finished: 100 rounds.")

    def give_feedback(self, points):
        if self.last_response is None:
            return

        self.bot.reward(self.last_response, points)
        self.set_feedback_enabled(False)
        self.last_response = None
        self.status.configure(text="Feedback recorded.")

    def close(self):
        try:
            self.bot.save()
        except OSError as error:
            messagebox.showerror("Could not save", str(error), parent=self.root)
            return

        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    ChatWindow(root)
    root.mainloop()