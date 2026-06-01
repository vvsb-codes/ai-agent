"""
Simple AI Agent using Anthropic Claude API
A ReAct-style agent that can reason and use tools to solve tasks.
"""

import os
import json
import math
import datetime
import anthropic

# ─── Tool Definitions ────────────────────────────────────────────────────────

def calculator(expression: str) -> str:
    """Safely evaluate a mathematical expression."""
    try:
        allowed = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
        result = eval(expression, {"__builtins__": {}}, allowed)
        return str(result)
    except Exception as e:
        return f"Error: {e}"


def get_current_datetime(timezone: str = "UTC") -> str:
    """Return the current date and time."""
    now = datetime.datetime.utcnow()
    return f"Current UTC datetime: {now.strftime('%Y-%m-%d %H:%M:%S')}"


def word_counter(text: str) -> str:
    """Count words, characters, and sentences in the given text."""
    words = len(text.split())
    chars = len(text)
    sentences = text.count('.') + text.count('!') + text.count('?')
    return json.dumps({"words": words, "characters": chars, "sentences": sentences})


def reverse_string(text: str) -> str:
    """Reverse the given string."""
    return text[::-1]


def list_to_uppercase(items: list) -> str:
    """Convert all strings in a list to uppercase."""
    return json.dumps([str(i).upper() for i in items])


# ─── Tool Registry ────────────────────────────────────────────────────────────

TOOLS = [
    {
        "name": "calculator",
        "description": "Evaluate a mathematical expression. Supports basic arithmetic and math functions like sqrt, sin, cos, etc.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "A valid Python math expression, e.g. '2 + 2', 'sqrt(16)', '3 ** 2'"
                }
            },
            "required": ["expression"]
        }
    },
    {
        "name": "get_current_datetime",
        "description": "Get the current UTC date and time.",
        "input_schema": {
            "type": "object",
            "properties": {
                "timezone": {
                    "type": "string",
                    "description": "Timezone (currently only UTC is supported)"
                }
            },
            "required": []
        }
    },
    {
        "name": "word_counter",
        "description": "Count the number of words, characters, and sentences in a given text.",
        "input_schema": {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "The text to analyze"
                }
            },
            "required": ["text"]
        }
    },
    {
        "name": "reverse_string",
        "description": "Reverse a given string.",
        "input_schema": {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "The string to reverse"
                }
            },
            "required": ["text"]
        }
    },
    {
        "name": "list_to_uppercase",
        "description": "Convert all items in a list to uppercase strings.",
        "input_schema": {
            "type": "object",
            "properties": {
                "items": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of strings to convert"
                }
            },
            "required": ["items"]
        }
    }
]

TOOL_FUNCTIONS = {
    "calculator": calculator,
    "get_current_datetime": get_current_datetime,
    "word_counter": word_counter,
    "reverse_string": reverse_string,
    "list_to_uppercase": list_to_uppercase,
}

# ─── Agent ────────────────────────────────────────────────────────────────────

class AIAgent:
    """A simple ReAct-style AI agent powered by Claude."""

    def __init__(self, model: str = "claude-opus-4-5", max_iterations: int = 10):
        self.client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
        self.model = model
        self.max_iterations = max_iterations
        self.system_prompt = (
            "You are a helpful AI assistant with access to several tools. "
            "Use the tools when needed to answer the user's question accurately. "
            "Think step by step. If a task requires multiple steps, break it down and use tools for each step."
        )

    def _execute_tool(self, tool_name: str, tool_input: dict) -> str:
        """Execute a tool and return its result as a string."""
        fn = TOOL_FUNCTIONS.get(tool_name)
        if fn is None:
            return f"Unknown tool: {tool_name}"
        try:
            return fn(**tool_input)
        except Exception as e:
            return f"Tool error: {e}"

    def run(self, user_message: str, verbose: bool = True) -> str:
        """
        Run the agent loop for a given user message.
        Returns the final answer as a string.
        """
        messages = [{"role": "user", "content": user_message}]

        if verbose:
            print(f"\n{'='*60}")
            print(f"User: {user_message}")
            print(f"{'='*60}")

        for iteration in range(self.max_iterations):
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                system=self.system_prompt,
                tools=TOOLS,
                messages=messages,
            )

            # Collect tool uses and text from this response
            tool_uses = [b for b in response.content if b.type == "tool_use"]
            text_blocks = [b for b in response.content if b.type == "text"]

            if verbose and text_blocks:
                for block in text_blocks:
                    print(f"\n[Agent thinking]: {block.text}")

            # If no tool calls → final answer
            if response.stop_reason == "end_turn" or not tool_uses:
                final_text = " ".join(b.text for b in text_blocks if hasattr(b, "text"))
                if verbose:
                    print(f"\n[Final Answer]: {final_text}")
                return final_text

            # Add assistant message with all content blocks
            messages.append({"role": "assistant", "content": response.content})

            # Process each tool use and collect results
            tool_results = []
            for tool_use in tool_uses:
                tool_name = tool_use.name
                tool_input = tool_use.input

                if verbose:
                    print(f"\n[Tool Call]: {tool_name}({json.dumps(tool_input)})")

                result = self._execute_tool(tool_name, tool_input)

                if verbose:
                    print(f"[Tool Result]: {result}")

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_use.id,
                    "content": result,
                })

            # Add all tool results in one user message
            messages.append({"role": "user", "content": tool_results})

        return "Agent reached maximum iterations without a final answer."


# ─── Demo ─────────────────────────────────────────────────────────────────────

def main():
    agent = AIAgent()

    tasks = [
        "What is the square root of 144 plus 3 raised to the power of 4?",
        "What is today's date and time?",
        "Count the words in this sentence: 'The quick brown fox jumps over the lazy dog.'",
        "Reverse the string 'Hello, World!'",
    ]

    for task in tasks:
        agent.run(task, verbose=True)
        print("\n")


if __name__ == "__main__":
    main()
