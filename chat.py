from backend.agents import run_agent
from backend.memory import ConversationMemory


memory = ConversationMemory()

print("=" * 55)
print("Welcome to NexaMind AI")
print("Intelligent Enterprise Knowledge Assistant")
print("Powered by LLMs, RAG and Agentic AI")
print("Type 'exit' to quit or 'clear' to reset.")
print("=" * 55)

while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("NexaMind AI: Goodbye!")
        break

    if question.lower() == "clear":
        memory.clear_history()
        print("Conversation history cleared.")
        continue

    if not question:
        continue

    try:
        result = run_agent(question, memory)

        print("\nSelected Agent:", result["intent"].upper())

        print("\nNexaMind AI:")
        print(result["answer"])

        if result["sources"]:
            print("\nRetrieved Sources:",
                  ", ".join(result["sources"]))

    except Exception as error:
        print("Error:", error)
