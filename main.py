from tools.parser_tool import parse_email


def main():
    """
    Main entry point of the AI Email Assistant.
    """

    print("\n=== AI EMAIL ASSISTANT ===\n")

    email_text = input("Paste your email text:\n\n")

    result = parse_email(email_text)

    print("\n=== PARSED EMAIL DATA ===\n")

    print("Sentences:")
    for sentence in result["sentences"]:
        print(f"- {sentence}")

    print("\nTasks:")
    for task in result["tasks"]:
        print(f"- {task}")

    print("\nKeywords:")
    print(", ".join(result["keywords"]))


if __name__ == "__main__":
    main()