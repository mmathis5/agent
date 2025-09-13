# Simple Agent System

A simple Python framework for creating an AI agent that can complete various tasks using OpenAI's API.

## Features

- **Simple Agent**: One versatile agent that can handle multiple types of tasks
- **Interactive Mode**: Command-line interface for real-time interaction
- **Easy to Use**: Minimal setup and straightforward API
- **Error Handling**: Robust error handling and response management
- **Programmatic Usage**: Use the agent in your own Python scripts

## Quick Start

### 1. Installation

```bash
pip install -r requirements.txt
```

### 2. Setup API Key

Create a `.env` file in your project directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the Interactive Agent

```bash
python agent_runner.py
```

### 4. Try Some Commands

- `What is the capital of France?`
- `Write a Python function to calculate fibonacci numbers`
- `Explain the benefits of renewable energy`
- `help` - Show available commands
- `exit` - Quit the program

## What the Agent Can Do

The simple agent is designed to handle various types of tasks:

- **Answer Questions**: General knowledge, explanations, definitions
- **Write Code**: Python, JavaScript, and other programming languages
- **Analyze Data**: Provide insights and analysis on various topics
- **Problem Solving**: Help with logical reasoning and problem-solving
- **Creative Tasks**: Writing, brainstorming, and creative projects

## Programmatic Usage

You can also use the agent in your own Python scripts:

```python
import asyncio
from agents import Agent, Runner

async def main():
    # Create an agent
    agent = Agent(
        instructions="You are a helpful assistant that can handle various tasks."
    )
    
    # Run a task
    response = await Runner.run(agent, "What is machine learning?")
    
    if response.success:
        print(response.content)
    else:
        print(f"Error: {response.error}")

asyncio.run(main())
```

See `example_usage.py` for more examples.

## Running Demos

To see the system in action with pre-defined tasks:

```bash
python agent_runner.py --demo
```

## Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `OPENAI_MODEL`: Model to use (default: gpt-3.5-turbo)

### Model Options

You can specify different OpenAI models when creating the agent:

```python
agent = Agent(
    instructions="You are helpful.",
    model="gpt-4"  # Use GPT-4 instead of default
)
```

## Error Handling

The system includes comprehensive error handling:

- API key validation
- Network error handling
- Graceful failure with error messages

## Examples

### Interactive Examples

```bash
# General question
> What is the weather like today?

# Coding task
> Write a function to validate email addresses

# Analysis task
> Compare Python vs JavaScript for web development

# Get help
> help
```

### Programmatic Examples

```python
# Single task
response = await Runner.run(agent, "Explain quantum computing")

# Multiple tasks in sequence
tasks = [
    "What is machine learning?",
    "Write a simple sorting algorithm",
    "Explain the benefits of renewable energy"
]

for task in tasks:
    response = await Runner.run(agent, task)
    print(response.content)
```

## Requirements

- Python 3.7+
- OpenAI API key
- Internet connection

## Dependencies

- `openai>=1.0.0` - OpenAI API client
- `python-dotenv>=1.0.0` - Environment variable management (optional)

## Setup Script

For easy setup, you can use the provided setup script:

```bash
python setup.py
```

This will:
1. Install required packages
2. Help you set up your API key
3. Test the installation

## License

This project is open source and available under the MIT License.
