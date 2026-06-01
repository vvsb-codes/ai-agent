# 🤖 Simple AI Agent

A clean, minimal **ReAct-style AI Agent** built in Python using the [Anthropic Claude API](https://docs.anthropic.com/). The agent reasons step-by-step and uses tools to answer questions accurately.

---

## ✨ Features

- **ReAct Loop** – The agent thinks, acts (calls a tool), observes the result, and repeats until it has a final answer.
- **Multi-tool support** – Ships with 5 built-in tools out of the box.
- **Interactive CLI** – Chat with the agent from your terminal.
- **Easy to extend** – Add new tools by registering a function + schema.
- **Fully tested** – Unit tests for every tool function.

---

## 🛠️ Built-in Tools

| Tool | Description |
|------|-------------|
| `calculator` | Evaluate math expressions (`sqrt`, `sin`, `cos`, `**`, etc.) |
| `get_current_datetime` | Returns the current UTC date and time |
| `word_counter` | Counts words, characters, and sentences in text |
| `reverse_string` | Reverses any string |
| `list_to_uppercase` | Converts all items in a list to uppercase |

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/vvsb-codes/ai-agent.git
cd ai-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set your API key

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

Get a free API key at [console.anthropic.com](https://console.anthropic.com).

### 4. Run the demo

```bash
python agent.py
```

### 5. Or start the interactive CLI

```bash
python main.py
```

---

## 💬 Example Session

```
You: What is the square root of 144 plus 3 raised to the power of 4?

[Agent thinking]: I'll calculate this step by step using the calculator tool.
[Tool Call]: calculator({"expression": "sqrt(144) + 3 ** 4"})
[Tool Result]: 93.0
[Final Answer]: The square root of 144 is 12, and 3 raised to the power of 4 is 81.
                Adding them together gives 93.
```

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

---

## 📁 Project Structure

```
ai-agent/
├── agent.py          # Core agent logic + tool definitions
├── main.py           # Interactive CLI
├── requirements.txt  # Python dependencies
├── tests/
│   └── test_agent.py # Unit tests for all tools
└── README.md
```

---

## ➕ Adding a New Tool

1. **Write the function** in `agent.py`:

```python
def my_tool(param: str) -> str:
    return param.upper()
```

2. **Register the schema** in the `TOOLS` list:

```python
{
    "name": "my_tool",
    "description": "Does something useful.",
    "input_schema": {
        "type": "object",
        "properties": {
            "param": {"type": "string", "description": "Input parameter"}
        },
        "required": ["param"]
    }
}
```

3. **Add to the function map**:

```python
TOOL_FUNCTIONS["my_tool"] = my_tool
```

That's it — the agent will automatically use your new tool when relevant.

---

## 📄 License

MIT License. See [LICENSE](LICENSE) for details.
