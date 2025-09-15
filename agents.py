"""
Simple Agent System for Task Completion

This module provides a simple agent that can complete various tasks using OpenAI's API.
"""

import asyncio
import os
from typing import Any, Dict, Optional
from dataclasses import dataclass
from openai import AsyncOpenAI

# Try to load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

@dataclass
class AgentResponse:
    """Response from an agent execution"""
    content: str
    success: bool
    metadata: Optional[Dict[str, Any]] = None
    error: Optional[str] = None

class Agent:
    """A simple agent that can handle various tasks"""
    
    def __init__(self, instructions: str = "You are a helpful assistant. Ask a follow up question if the user's response is not clear.", model: str = "gpt-3.5-turbo"):
        self.instructions = instructions
        self.model = model
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        # Maintain a running conversation
        self.history = [
            {"role": "system", "content": self.instructions}
        ]

    async def execute(self, task: str, **kwargs) -> AgentResponse:
        """Execute a task and return the result"""
        try:
            # Append the new user turn
            self.history.append({"role": "user", "content": task})
            
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=self.history,
                **kwargs
            )
            
            content = response.choices[0].message.content

            # Append the assistant turn to history
            self.history.append({"role": "assistant", "content": content})
            
            return AgentResponse(
                content=content,
                success=True,
                metadata={"model": self.model}
            )
        except Exception as e:
            return AgentResponse(
                content="",
                success=False,
                error=str(e)
            )

class Runner:
    """Simple runner class for executing tasks with an agent"""
    
    @staticmethod
    async def run(agent: Agent, task: str, **kwargs) -> AgentResponse:
        """Run a task with an agent"""
        return await agent.execute(task, **kwargs)
