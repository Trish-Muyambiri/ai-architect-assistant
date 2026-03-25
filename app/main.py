from services.llm_service import generate_response

def load_prompt():
    with open("app/prompts/architect_prompt.txt", "r", encoding="utf-8") as f:
        return f.read()

def main():
    prompt = load_prompt()

    print("=== AI Architect Assistant ===")
    user_input = input("Describe your architecture problem:\n")

    response = generate_response(prompt, user_input)

    print("\n=== Response ===\n")
    print(response)

if __name__ == "__main__":
    main()