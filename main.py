"""
Interactive CLI for the AI Agent
Run this script to chat with the agent interactively.
"""

import os
import sys
from agent import AIAgent


def check_api_key():
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        print("❌  ANTHROPIC_API_KEY environment variable is not set.")
        print("    Export it with: export ANTHROPIC_API_KEY='your-key-here'")
        sys.exit(1)


def print_banner():
    print("""
╔══════════════════════════════════════════════════════════╗
║              🤖  Simple AI Agent  🤖                     ║
║          Powered by Claude (Anthropic API)               ║
║                                                          ║
║  Available tools:                                        ║
║    • calculator       – math expressions                 ║
║    • get_current_datetime – current UTC time             ║
║    • word_counter     – word/char/sentence stats         ║
║    • reverse_string   – reverse any string               ║
║    • list_to_uppercase – uppercase a list                ║
║                                                          ║
║  Type 'quit' or 'exit' to leave.                        ║
╚══════════════════════════════════════════════════════════╝
""")


def main():
    check_api_key()
    print_banner()

    agent = AIAgent()

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye! 👋")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit"):
            print("Goodbye! 👋")
            break

        agent.run(user_input, verbose=True)


if __name__ == "__main__":
    main()
