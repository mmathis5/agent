"""
Simple Agent Runner

This script provides an interactive interface for running a simple agent
to complete various tasks using OpenAI's API.
"""

from agents import Agent, Runner
import asyncio
import os

# Try to load dotenv, but don't fail if it's not available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Warning: python-dotenv not installed. Please set OPENAI_API_KEY environment variable directly.")

def create_agent():
    """Create and configure the agent"""
    return Agent(
        instructions="You are a helpful assistant that can handle various tasks including answering questions, writing code, analyzing data, and more."
    )

async def interactive_mode(agent: Agent):
    """Run the agent system in interactive mode"""
    print("🤖 Simple Agent System Ready!")
    print("Commands:")
    print("  - Type your task or question")
    print("  - Type 'exit' to quit")
    print("  - Type 'help' for more options")
    print()
    
    while True:
        try:
            user_input = input("> ").strip()
            
            if user_input.lower() == "exit":
                print("Goodbye! 👋")
                break
            elif user_input.lower() == "help":
                print_help()
                continue
            elif not user_input:
                continue
            
            # Execute the task
            print("🔄 Processing your request...")
            response = await Runner.run(agent, user_input)
            
            if response.success:
                print(f"✅ Response:\n{response.content}")
                if response.metadata:
                    print(f"📊 Model: {response.metadata.get('model', 'Unknown')}")
            else:
                print(f"❌ Error: {response.error}")
            
            print()
            
        except KeyboardInterrupt:
            print("\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")

def print_help():
    """Print help information"""
    print("\n📖 Help:")
    print("This is a simple agent that can help with various tasks:")
    print("  - Answer questions")
    print("  - Write and explain code")
    print("  - Analyze data and provide insights")
    print("  - Help with problem-solving")
    print("  - And much more!")
    print("\nExamples:")
    print("  - 'What is the capital of France?'")
    print("  - 'Write a Python function to calculate fibonacci numbers'")
    print("  - 'Explain the benefits of renewable energy'")
    print("  - 'help' - Show this help")
    print("  - 'exit' - Quit the program")
    print()

async def demo_tasks(agent: Agent):
    """Run some demo tasks to showcase the system"""
    print("🚀 Running demo tasks...\n")
    
    demo_tasks = [
        "What is the difference between Python lists and tuples?",
        "Write a Python function to sort a list of dictionaries by a specific key",
        "Explain the benefits and challenges of remote work"
    ]
    
    for i, task in enumerate(demo_tasks, 1):
        print(f"Demo {i}: {task}")
        response = await Runner.run(agent, task)
        
        if response.success:
            print(f"✅ {response.content[:200]}...")
        else:
            print(f"❌ Error: {response.error}")
        print()

async def main():
    """Main function"""
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found in environment variables.")
        print("Please create a .env file with your OpenAI API key:")
        print("OPENAI_API_KEY=your_key_here")
        return
    
    # Create agent
    agent = create_agent()
    
    # Check if user wants to run demos
    if len(os.sys.argv) > 1 and os.sys.argv[1] == "--demo":
        await demo_tasks(agent)
        return
    
    # Run interactive mode
    await interactive_mode(agent)

if __name__ == "__main__":
    asyncio.run(main())
