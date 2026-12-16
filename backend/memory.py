class ConversationMemory:

    def __init__(self, max_history=10):
        self.history = []
        self.max_history = max_history

    def add_message(self, question, answer):
        self.history.append({
            "question": question,
            "answer": answer
        })

        self.history = self.history[-self.max_history:]

    def get_history(self):
        return self.history.copy()

    def get_formatted_history(self):
        if not self.history:
            return "No previous conversation."

        formatted = []

        for message in self.history:
            formatted.append(
                f"User: {message['question']}\n"
                f"Assistant: {message['answer']}"
            )

        return "\n\n".join(formatted)

    def clear_history(self):
        self.history.clear()
