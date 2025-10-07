import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init(autoreset=True)

# ----- Function Definitions -----
def show_processing_animation():
    print(f"{Fore.CYAN}Analyzing...", end="", flush=True)
    for _ in range(3):
        print(".", end="", flush=True)
    print()

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        return "Positive", polarity
    elif polarity < 0:
        return "Negative", polarity
    else:
        return "Neutral", polarity

def execute_command(command, conversation_history):
    cmd = command.lower()
    if cmd == "summary":
        display_summary(conversation_history)
    elif cmd == "reset":
        conversation_history.clear()
        print(f"{Fore.BLUE}Conversation history has been reset.{Style.RESET_ALL}")
    elif cmd == "history":
        display_history(conversation_history)
    elif cmd == "help":
        print(f"{Fore.CYAN}Available commands: summary, reset, history, help, exit{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}Unknown command. Type 'help' for a list of commands.{Style.RESET_ALL}")

def get_valid_name():
    while True:
        name = input(f"{Fore.MAGENTA}Enter your agent name: {Style.RESET_ALL}").strip()
        if name.isalpha():
            return name
        else:
            print(f"{Fore.RED}Name must only contain letters. Try again.{Style.RESET_ALL}")

def display_history(history):
    if not history:
        print(f"{Fore.YELLOW}No conversation history available.{Style.RESET_ALL}")
    else:
        print(f"{Fore.CYAN}Conversation history:{Style.RESET_ALL}")
        for idx, (text, polarity, sentiment) in enumerate(history, start=1):
            color = Fore.GREEN if sentiment=="Positive" else Fore.RED if sentiment=="Negative" else Fore.YELLOW
            emoji = "😃" if sentiment=="Positive" else "😟" if sentiment=="Negative" else "😐"
            print(f"{idx}. {color}{emoji} \"{text}\" [polarity: {polarity:.2f}], [{sentiment}]{Style.RESET_ALL}")

def display_summary(history):
    pos = sum(1 for _, _, s in history if s=="Positive")
    neg = sum(1 for _, _, s in history if s=="Negative")
    neu = sum(1 for _, _, s in history if s=="Neutral")
    total = len(history)
    print(f"{Fore.CYAN}----- Sentiment Summary -----{Style.RESET_ALL}")
    print(f"Total messages: {total}")
    print(f"{Fore.GREEN}Positive: {pos}{Style.RESET_ALL}")
    print(f"{Fore.RED}Negative: {neg}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Neutral: {neu}{Style.RESET_ALL}")

def save_summary_to_file(username, history):
    filename = f"{username}_sentiment_analysis.txt"
    with open(filename, "w") as file:
        pos = sum(1 for _, _, s in history if s=="Positive")
        neg = sum(1 for _, _, s in history if s=="Negative")
        neu = sum(1 for _, _, s in history if s=="Neutral")
        file.write(f"Sentiment Analysis Report for Agent {username}\n")
        file.write(f"Total messages: {len(history)}\n")
        file.write(f"Positive: {pos}\n")
        file.write(f"Negative: {neg}\n")
        file.write(f"Neutral: {neu}\n")
    print(f"{Fore.CYAN}Summary saved to {filename}{Style.RESET_ALL}")

# ----- Main Chatbot Loop -----
def main():
    print(f"{Fore.CYAN}Welcome to Sentiment Spy!{Style.RESET_ALL}")
    user_name = get_valid_name()
    conversation_history = []

    print(f"\n{Fore.CYAN}Hello, Agent {user_name}!{Style.RESET_ALL}")
    print("Type a sentence and I will analyze its sentiment.")
    print(f"Commands: {Fore.YELLOW}summary, reset, history, help, exit{Style.RESET_ALL}\n")

    while True:
        user_input = input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()
        if not user_input:
            print(f"{Fore.RED}Please enter text or a command.{Style.RESET_ALL}")
            continue

        if user_input.lower() == "exit":
            display_summary(conversation_history)
            save_summary_to_file(user_name, conversation_history)
            print(f"{Fore.CYAN}Goodbye, Agent {user_name}!{Style.RESET_ALL}")
            break
        elif user_input.lower() in ["summary", "reset", "history", "help"]:
            execute_command(user_input, conversation_history)
            continue

        show_processing_animation()
        sentiment, polarity = analyze_sentiment(user_input)
        conversation_history.append((user_input, polarity, sentiment))

        color = Fore.GREEN if sentiment=="Positive" else Fore.RED if sentiment=="Negative" else Fore.YELLOW
        emoji = "😃" if sentiment=="Positive" else "😟" if sentiment=="Negative" else "😐"
        print(f"{color}{emoji} \"{user_input}\" [polarity: {polarity:.2f}], [{sentiment}]{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
