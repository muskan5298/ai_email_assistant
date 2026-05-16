import re


def parse_email(email_text):
    """
    Parse email text and extract useful information.

    Args:
        email_text (str): Raw email content.

    Returns:
        dict: Structured email information.
    """

    # Remove extra spaces
    cleaned_text = email_text.strip()

    # Split email into sentences
    sentences = re.split(r'[.!?]', cleaned_text)

    # Remove empty sentences
    sentences = [sentence.strip() for sentence in sentences if sentence.strip()]

    # Find simple task-related sentences
    task_keywords = ["submit", "send", "complete", "finish", "review", "update"]

    tasks = []

    for sentence in sentences:
        for keyword in task_keywords:
            if keyword.lower() in sentence.lower():
                tasks.append(sentence)
                break

    # Extract simple keywords
    words = re.findall(r'\b\w+\b', cleaned_text.lower())

    keywords = list(set(words))

    return {
        "sentences": sentences,
        "tasks": tasks,
        "keywords": keywords
    }