"""
Example usage of the Simple Agent System

This script demonstrates how to use the simple agent system programmatically
without the interactive interface.
"""

import asyncio
from agents import Agent, Runner

async def main():
    """Example of using the simple agent programmatically"""
    
    # Create an agent
    agent = Agent(
        instructions="You are a helpful assistant that can handle various tasks including answering questions, writing code, analyzing data, and more."
    )
    
    # Example 1: Simple question
    print("=== Example 1: Simple Question ===")
    response = await Runner.run(agent, "What is the capital of Japan?")
    if response.success:
        print(f"Response: {response.content}")
    else:
        print(f"Error: {response.error}")
    print()
    
    # Example 2: Coding task
    print("=== Example 2: Coding Task ===")
    response = await Runner.run(agent, "Write a Python function to check if a number is prime")
    if response.success:
        print(f"Response: {response.content}")
    else:
        print(f"Error: {response.error}")
    print()
    
    # Example 3: Analysis task
    print("=== Example 3: Analysis Task ===")
    response = await Runner.run(agent, "What are the main advantages of using Python for data science?")
    if response.success:
        print(f"Response: {response.content}")
    else:
        print(f"Error: {response.error}")
    print()
    
    # Example 4: Multiple tasks in sequence
    print("=== Example 4: Multiple Tasks ===")
    tasks = [
        "What is machine learning?",
        "Write a simple sorting algorithm in Python",
        "Explain the benefits of renewable energy"
    ]
    
    for i, task in enumerate(tasks, 1):
        print(f"Task {i}: {task}")
        response = await Runner.run(agent, task)
        if response.success:
            print(f"Response: {response.content[:150]}...")
        else:
            print(f"Error: {response.error}")
        print()

if __name__ == "__main__":
    asyncio.run(main())
