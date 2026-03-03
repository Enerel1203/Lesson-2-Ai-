from textblob import TextBlob

print("Welcome to Sentiment Spy!")

name = input("Enter your name: ").strip()
if not name:
    name = "Mystery Agent"

conversation_history = []

print(f"\nHello, Agent {name}!")
print("Type sentences and I will detect their sentiment (positive, negative, neutral).")
print("Commands: history, reset, exit\n")

while True:
    user_input = input(">> ").strip()
    if not user_input:
        print("Please type something or a valid command.")
        continue

    command = user_input.lower()

    if command == "exit":
        print(f"\nFinal Sentiment Report for {name}:")
        positives = sum(1 for _, _, s in conversation_history if s == "Positive")
        negatives = sum(1 for _, _, s in conversation_history if s == "Negative")
        neutrals = sum(1 for _, _, s in conversation_history if s == "Neutral")
        total = len(conversation_history)
        print(f"Total messages: {total}")
        print(f"Positive: {positives}")
        print(f"Negative: {negatives}")
        print(f"Neutral: {neutrals}")
        print(f"Goodbye, Agent {name}!")
        break

    elif command == "reset":
        conversation_history.clear()
        print("Conversation history cleared.")
        continue

    elif command == "history":
        if not conversation_history:
            print("No conversation history.")
        else:
            print("Conversation History:")
            for idx, (text, polarity, sentiment) in enumerate(conversation_history, start=1):
                print(f"{idx}. {text} (Polarity: {polarity:.2f}, Sentiment: {sentiment})")
        continue

    # Sentiment analysis
    polarity = TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
        sentiment = "Positive"
    elif polarity < -0.25:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    conversation_history.append((user_input, polarity, sentiment))
    print(f"Sentiment detected: {sentiment} (Polarity: {polarity:.2f})")