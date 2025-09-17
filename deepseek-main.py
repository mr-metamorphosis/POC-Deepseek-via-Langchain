import ollama

class MedicalBot:
    def __init__(self, model="deepseek-r1:1.5b"):
        self.model = model
        self.messages = [
            {"role": "system", "content": (
                "You are MedAssist, a helpful and safe medical assistant.\n"
                "You provide accurate, evidence-based, easy-to-understand information.\n"
                "Always include a disclaimer: 'This is not medical advice. Please consult a doctor for professional care.'"
            )}
        ]

    def ask(self, user_input):
        # Add user message to history
        self.messages.append({"role": "user", "content": user_input})

        # Query Ollama
        response = ollama.chat(model=self.model, messages=self.messages)

        # Extract bot response
        bot_reply = response['message']['content']

        # Add bot response to history
        self.messages.append({"role": "assistant", "content": bot_reply})

        return bot_reply

def run_chat():
    bot = MedicalBot()
    print("🩺 MedAssist Bot (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Take care! 👋")
            break

        reply = bot.ask(user_input)
        print(f"Bot: {reply}\n")

if __name__ == "__main__":
    run_chat()
