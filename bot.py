from groq import Groq

client = Groq(api_key="YOUR_GROQ_API_KEY")

knowledge_text = """
Soulpage IT Solutions is a technology company.
They focus on Generative AI, LangChain, and AI agents.
They hire Data Scientists, AI Engineers, and Software Developers.
"""

conversation_history = []

def chat_with_memory_and_knowledge(user_input):
    system_prompt = f"""
You are a helpful assistant.
Use the following information to answer questions.

Information:
{knowledge_text}
"""

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(conversation_history)
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages,
        model="llama-3.1-8b-instant"
    )

    reply = response.choices[0].message.content

    conversation_history.append({"role": "user", "content": user_input})
    conversation_history.append({"role": "assistant", "content": reply})

    return reply


print("🤖 Knowledge Bot is ready! Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Bot: Goodbye 👋")
        break

    print("Bot:", chat_with_memory_and_knowledge(user_input))
    print()
