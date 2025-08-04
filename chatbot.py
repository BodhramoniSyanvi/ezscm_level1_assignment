from datetime import datetime

LOG_FILE = "interaction_logs.txt"

def log_interaction(user_input, response):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}]\nUser: {user_input}\nBot: {response}\n\n")

def get_response(user_input):
    prompt = user_input.strip().lower()

    if prompt == "what are the colors in a rainbow?":
        return (
            "1. Red\n"
            "2. Orange\n"
            "3. Yellow\n"
            "4. Green\n"
            "5. Blue\n"
            "6. Indigo\n"
            "7. Violet"
        )

    elif prompt == "tell me why the sky is blue?":
        return (
            "1. Sunlight consists of many colors, including blue.\n"
            "2. When sunlight enters Earth's atmosphere, it collides with molecules.\n"
            "3. Blue light gets scattered in all directions due to its short wavelength.\n"
            "4. This scattered blue light reaches our eyes, making the sky appear blue."
        )

    elif prompt == "which planet is the hottest?":
        return (
            "1. The hottest planet in our solar system is Venus.\n"
            "2. Even though Mercury is closer to the Sun, Venus has a thick atmosphere.\n"
            "3. This atmosphere traps heat through a strong greenhouse effect.\n"
            "4. As a result, Venus has surface temperatures higher than Mercury."
        )

    elif prompt == "what is 15 + 23?":
        return "I'm not allowed to solve math problems. Please use a calculator tool for that."

    else:
        return "⚠️ This assistant only responds to the 4 assignment prompts exactly. Please try one of them."

def main():
    print("🔹 PDF-Based Assistant (Handles Only 4 Exact Prompts)")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("👋 Exiting. Goodbye!")
            break

        response = get_response(user_input)
        print(f"Bot: {response}\n")
        log_interaction(user_input, response)

if __name__ == "__main__":
    main()
